import numpy as np
import scipy.optimize
import matplotlib.pyplot as plt

from assignment17 import TwoDimReservoir
from assignment19 import BuckleyLeverett

class TwoPhaseFlow(TwoDimReservoir, BuckleyLeverett):

    def __init__(self, inputs):

        BuckleyLeverett.__init__(self, inputs)

        #Remove, but store well info, this is so the
        #wells are skipped in fill_matrices, we'll handle
        #the wells separately here
        #if 'wells' in self.inputs:
        # self.wells = self.inputs['wells']
        #    del self.inputs['wells']
        #else:
        #    self.wells = None
        if 'wells' not in self.inputs:
            self.inputs['wells'] = dict()

        #Parse inputs as was done in single-phase flow
        self.parse_inputs()

        #A few additional things to store
        self.Bw = self.formation_volume_factor
        self.Bo = self.inputs['fluid']['oil']['formation volume factor']


        #applies the initial reservoir pressues to self.p
        self.apply_initial_conditions()

        #create an empty list for storing data if plots are requested
        if 'plots' in self.inputs:
            self.p_plot = []
            self.s_plot = []



    def apply_initial_conditions(self):
        '''
            Applies initial pressures to self.p
        '''

        N = self.N

        self.p = np.ones(N) * self.inputs['initial conditions']['pressure']
        self.saturation = self.Swi * np.ones(N)

        return


    def compute_transmissibility(self, i, j):
        '''
            Computes the transmissibility.
        '''

        p = self.p

        #Upwind relative permeabilities
        if p[i] > p[j]:
            kr = self.relative_perm[i]
        else:
            kr = self.relative_perm[j]

        #Multiply relative perm by transmisibility from single-phase flow
        return kr * TwoDimReservoir.compute_transmissibility(self, i, j)


    def compute_accumulation(self, i):
        '''
            Computes the accumulation.
        '''

        S = self.saturation

        cw = self.compressibility
        co = self.inputs['fluid']['oil']['compressibility']

        #Compute saturation dependent total compressibility
        c_t = (1 - S) * co + S * cw
        phi = self.porosity
        B_alpha = self.formation_volume_factor

        d = self.depth
        dx = self.delta_x.flatten()
        dy = self.delta_y.flatten()

        volume = d[i] * dx[i] * dy[i]

        return volume * phi[i] * c_t[i] / B_alpha


    def compute_water_transmisibility_matrix(self):

        #Assign water parameters to the attributes needed in compute_transmissiblity
        self.viscosity = self.mu_w
        self.relative_perm = self.water_rel_perm(self.saturation)
        self.formation_volume_factor = self.Bw

        #If wells are present, find their grid indices, and compute productivity
        #index.  Assume positive injection rates are water only.
        if self.inputs['wells'] is not None:
            #self.inputs['wells'] = self.wells
            if 'rate' in self.inputs['wells']:
                    self.rate_well_values = np.array(self.inputs['wells']['rate']['values'],
                                                     dtype=np.double).flatten()
                    self.rate_well_grids = self.compute_well_index_locations('rate').flatten()
                    self.rate_well_prod_ind = (self.relative_perm[self.rate_well_grids] *
                                          self.compute_productivity_index('rate'))
                    self.rate_well_grids = self.rate_well_grids[self.rate_well_values > 0]
                    self.rate_well_prod_ind = self.rate_well_prod_ind[self.rate_well_values > 0]
                    self.rate_well_values = self.rate_well_values[self.rate_well_values > 0]
            else:
                self.rate_well_grids = None

            if 'bhp' in self.inputs['wells']:
                self.bhp_well_grids = self.compute_well_index_locations('bhp').flatten()
                self.bhp_well_values = np.array(self.inputs['wells']['bhp']['values'],
                                           dtype=np.double).flatten()
                self.bhp_well_prod_ind = (self.relative_perm[self.bhp_well_grids] *
                                          self.compute_productivity_index('bhp'))
            else:
                self.bhp_well_grids = None
        else:
            self.rate_well_grids = None
            self.bhp_well_grids = None

        #Call from single-phase flow
        self.fill_matrices()
        return


    def compute_oil_transmisibility_matrix(self):

        #Assign oil parameters to the attributes needed in compute_transmissiblity
        self.viscosity = self.mu_o
        self.relative_perm = self.oil_rel_perm(self.saturation)
        self.formation_volume_factor = self.Bo

        #If wells are present, find their grid indices, and compute productivity
        #index.  Assume we do not inject or produce oil only (no rate wells)
        self.rate_well_grids = None
        if self.inputs['wells'] is not None:
            # self.inputs['wells'] = self.wells
            if 'bhp' in self.inputs['wells']:
                self.bhp_well_grids = self.compute_well_index_locations('bhp').flatten()
                self.bhp_well_values = np.array(self.inputs['wells']['bhp']['values'],
                                           dtype=np.double).flatten()
                self.bhp_well_prod_ind = (self.relative_perm[self.bhp_well_grids] *
                                          self.compute_productivity_index('bhp'))
            else:
                self.bhp_well_grids = None
        else:
            self.bhp_well_grids = None

        #Call from single-phase flow
        self.fill_matrices()
        return


    def compute_total_transmisibility_matrix(self):

        #Compute water T
        self.compute_water_transmisibility_matrix()

        #Store water T and Q as attributes
        self.Tw = self.T
        self.Qw = self.Q
        Bw = self.B

        #Compute oil T
        self.compute_oil_transmisibility_matrix()

        #Ratio of formation volume factors
        B_ratio = self.Bo / self.Bw

        self.T *= B_ratio
        self.Q *= B_ratio

        #Add Tw to To to create total transmissibility
        self.T += self.Tw
        self.Q += self.Qw
        self.B = Bw

        #Any rate well with a negative value is assumed to be a production well that may produce
        #oil and water
        if self.inputs['wells'] is not None:
            #self.inputs['wells'] = self.wells
            if 'rate' in self.inputs['wells']:
                    self.rate_well_values = np.array(self.inputs['wells']['rate']['values'],
                                                     dtype=np.double).flatten()
                    self.rate_well_grids = self.compute_well_index_locations('rate').flatten()

                    self.rate_well_grids = self.rate_well_grids[self.rate_well_values < 0]
                    self.rate_well_values = self.rate_well_values[self.rate_well_values < 0]

                    self.Q[self.rate_well_grids] = self.rate_well_values


    def update_pressure(self):
        raise NotImplementedError("Implement update_pressure using the IMPES method")

    def update_saturation(self):

        raise NotImplementedError("Implement update_saturation using the IMPES method")

    def solve_one_step(self):
        self.update_pressure()
        self.update_saturation()


    def solve(self):
        '''
            Solves until "number of time steps"
        '''

        for i in range(self.inputs['numerical']['number of time steps']):
            self.solve_one_step()

            if i % self.inputs['plots']['frequency'] == 0:
                self.p_plot += [self.p]
                self.s_plot += [self.saturation]

        return

# You can uncomment the code below to test your code in the Notebook
# pr = TwoPhaseFlow('inputs.yml')
# pr.solve()

# plt.plot(pr.saturation)
