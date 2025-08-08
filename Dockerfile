FROM astrocrpublic.azurecr.io/runtime:3.0-4


# install dbt into a virtual environment
# RUN python -m venv dbt_venv && \
#     source dbt_venv/bin/activate && \
#     pip install dbt-snowflake && \
#     deactivate

RUN python -m venv /home/astro/dbt_venv && \
    source /home/astro/dbt_venv/bin/activate && \
    pip install dbt-snowflake && \
    deactivate
    
RUN mkdir /home/astro/.dbt && \
    cp /usr/local/airflow/profiles.yml /home/astro/.dbt  