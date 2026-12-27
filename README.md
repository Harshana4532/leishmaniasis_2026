# Environmental memory, vector biology and the changing epidemiology of cutaneous leishmaniasis in Sri Lanka

Code and data companion to the 27 December 2026 Acta Tropica manuscript.

## Start here
Python 3.10+; run from this repository root.

    python -m pip install -r requirements.txt
    python run_reproduction.py

Install Latin Modern Roman fonts for the final figure typography. The quick reproduction checks the weekly and monthly case panel and regenerates the five main figures under generated/figures. The figures use the saved numerical input tables, not newly estimated regressions. Raw notification totals and the pre/post transition inventory are checked against the analytical panel. This does not independently verify each original WER.

## Model re-estimation and numerical diagnostics
Install the model dependencies, then restore the original input layout:

    python -m pip install -r requirements-models.txt
    python code/restore_archive_inputs.py

All stages use local data; data acquisition scripts may require external credentials. Set LEISH_DATA_ROOT to the absolute path of historical/S1_S3_regime for the S3 regime scripts. Run from each indicated directory, retaining an untouched copy of the original parameter records.

- S1–S3: historical/S1_S3_regime contains acquisition, count, vector, joint and regime modelling scripts. The earlier/ subdirectories contain supplementary original numerical scripts and small input/result tables. In LEISH_JOINT_STAGE run run_stage.py and extra_checks.py; in LEISH_JOINT_REFIT run prepare_inputs.py, refit.py, extra/refit_feedback.py and summarize.py. In LEISH_REGIME run refit_predictive.py, adaptive_models.py, refit_joint.py, phase_diagnostics.py, summarize.py. Older acquisition routines may need their original input paths or additional external sources.
- S4: from historical/S4_dynamics run python dynamical_transition.py inputs/LEISH_COMPLETE_EXTENDED_ECOLOGICAL_DATA.zip; from transition_diagnostics run python analyze.py ../inputs, python sensitivity.py ../inputs, python extra_sensitivity.py.
- S5: from historical/S5_multiscale/analysis run python fit_biology.py --workers 4 --maxiter 35, then score.py, recovery.py, filter.py and diagnostics.py. Alternatively replay_saved_fits.py regenerates missing arrays from the recorded fitted parameters, with objective checks; it has not been executed in the packaging environment.
- S6: from historical/S6_environmental_pathways/LEISH_ENV_PARAMETER run python fit_environment.py (model-specific optimizer budget/settings are described in the supplement), then evaluate_environment.py, audit_environment.py, pathway_diagnostics.py, restart_check.py and make_figures.py. Alternatively replay_saved_fits.py reconstructs missing prediction arrays using saved parameter vectors. The two held-out E6 arrays needed by S7 are included as inputs. For an independent refit use a fresh copy and remove the existing NPZ files so the original fit driver will not skip them.
- S7: from historical/S7_synthesis run longitudinal.py, time_controls.py, spatial_counts.py, snapshot_analysis.py --master master_vegetation_sensitivity.csv and hybrid.py, then figures_new.py. The model uses 26 regions; the 22-region subset is a sensitivity comparison, not a data correction.

Each script and its numerical input is retained where needed for the current analysis. Compact reference tables in results/reported/ are inputs for the main figures. Saved optimizer JSON records and the two E6 prediction arrays enable numerical replay, distinct from optimization from scratch. Bulky regenerable S5/S6 state arrays and redundant manuscript, PDF, image and report files are omitted. Some exploratory acquisition and predecessor routines require layout adaptation or original source access; we do not certify full historical refitting. The quick audit and figure generation were run; all historical fits were not rerun. Optimization results can depend on software versions and numerical settings.

## Data and attribution
- data/source: WER notification table and entomology workbook (Senanayake et al., 2024, doi:10.1371/journal.pntd.0012675, https://github.com/PrasadLiyanage/Sand_fly_SriLanka).
- data/processed: exact weekly ecological master (gzip), monthly panel, geographic boundaries, adjacency matrix, vector linkage.
- archives: two data-only input bundles for scripts that read named ZIP members.
- data/aggregate: numerical checks on notifications and person-time.

Original environmental and contextual sources: NASA POWER, ERA5-Land, MODIS, Hansen Global Forest Change, SRTM and Sri Lanka Department of Census and Statistics. Confirm the applicable redistribution terms and author approval before making the repository public. No manuscript, supplement, pre-rendered figures or manuscript files belong in this code-and-data repository. Unzip and commit the contents, not the enclosing ZIP. Generated figures and outputs should not be committed.
