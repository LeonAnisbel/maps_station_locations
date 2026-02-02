# This project is used to create maps of station locations
>It contains the scripts to create the maps with the station locations used for the model evaluation 
considered in [Leon-Marcos et al. 2025a](https://doi.org/10.5194/gmd-18-4183-2025), [Leon-Marcos et al. 2026](https://doi.org/10.5194/acp-26-1109-2026)
and the doctoral theis of Leon-Marcos 2026 (https://nbn-resolving.de/urn:nbn:de:bsz:15-qucosa2-1019511).

### Region classification based on ATom aircraft campaign
* [ATom_flights_region_classification.ipynb](ATom_region_classification/ATom_flights_region_classification.ipynb) defines and plots 
the global map with the region definition of ATom aircraft campaigns. ATom data is available on [Zenodo](10.5281/zenodo.17582048).

### Station locations of ground-based observations
* Run [Obs_sites_global_map_thesis.py](ground_based_obs/Obs_sites_global_map_thesis.py) to create global map of locations of
ocean and aerosol observations in two individual maps. This is used in Leon-Marcos 2026 (https://nbn-resolving.de/urn:nbn:de:bsz:15-qucosa2-1019511).
* Run [Observation_sites_seawater_aerosol_paper.ipynb](ground_based_obs/Observation_sites_seawater_aerosol_paper.ipynb) to create global map of locations of
ocean and aerosol observations as one map. This is used in [Leon-Marcos et al. 2025a](https://doi.org/10.5194/gmd-18-4183-2025).
Both use the station locations in [SEAWATER_data.csv](observations/SEAWATER_data.csv).

### Arctic station locations
* Run [main.py](Arctic_all_stations/main.py) to plot Arctic map with station locations where primary biological particle 
data was available. It relies on the station locations in [ArcticOA_dataset_PBOA.csv](observations/ArcticOA_dataset_PBOA.csv)
