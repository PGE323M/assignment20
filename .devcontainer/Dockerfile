FROM mcr.microsoft.com/devcontainers/miniconda:0-3

# Keep the base image's Conda tooling separate from the numerical environment.
COPY environment.yml /tmp/assignment20-environment.yml
RUN conda env create --name assignment20 --file /tmp/assignment20-environment.yml \
    && /opt/conda/envs/assignment20/bin/python -m ipykernel install \
        --prefix=/opt/conda/envs/assignment20 --name assignment20 \
        --display-name "Python (assignment20)" \
    && conda config --system --set auto_activate_base false \
    && conda clean --all --yes \
    && rm /tmp/assignment20-environment.yml
# Login shells reset PATH; preserve all existing profiles and add only this path.
RUN printf '%s\n' 'export PATH="/opt/conda/envs/assignment20/bin:$PATH"' > /etc/profile.d/zz-assignment20-path.sh
ENV PATH="/opt/conda/envs/assignment20/bin:${PATH}"
