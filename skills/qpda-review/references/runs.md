# Runs

<!-- Rendered from config/chapters.tsv, config/sections.tsv, config/standards.tsv, config/runs.tsv, config/run_sections.tsv, config/features.tsv and config/feature_terms.tsv by `qpda sync`. -->

## G docs & tests

- id: `general_docs_tests`
- chapter: General Standards for Statistical Software (`general`)
- sections: G1 Documentation, G5 Testing

### Standards

- `G1.0` Primary reference: [config/standards/general.md#L60](config/standards/general.md#L60)
- `G1.1` Novelty of the implementation: [config/standards/general.md#L71](config/standards/general.md#L71)
- `G1.2` Life cycle statement: [config/standards/general.md#L86](config/standards/general.md#L86)
- `G1.3` Statistical terminology: [config/standards/general.md#L112](config/standards/general.md#L112)
- `G1.4` Function documentation: [config/standards/general.md#L130](config/standards/general.md#L130)
- `G1.4a` Internal function documentation: [config/standards/general.md#L133](config/standards/general.md#L133)
- `G1.5` Code for published performance claims: [config/standards/general.md#L150](config/standards/general.md#L150)
- `G1.6` Comparison with alternative implementations: [config/standards/general.md#L157](config/standards/general.md#L157)
- `G5.0` Standard test data sets: [config/standards/general.md#L460](config/standards/general.md#L460)
- `G5.1` Available test data sets: [config/standards/general.md#L464](config/standards/general.md#L464)
- `G5.2` Tests of errors and warnings: [config/standards/general.md#L470](config/standards/general.md#L470)
- `G5.2a` Unique error and warning messages: [config/standards/general.md#L472](config/standards/general.md#L472)
- `G5.2b` Tests triggering every message: [config/standards/general.md#L474](config/standards/general.md#L474)
- `G5.3` Absence of missing or undefined outputs: [config/standards/general.md#L477](config/standards/general.md#L477)
- `G5.4` Correctness tests: [config/standards/general.md#L486](config/standards/general.md#L486)
- `G5.4a` Correctness tests for new methods: [config/standards/general.md#L490](config/standards/general.md#L490)
- `G5.4b` Tests against previous implementations: [config/standards/general.md#L496](config/standards/general.md#L496)
- `G5.4c` Reference values from publications: [config/standards/general.md#L501](config/standards/general.md#L501)
- `G5.5` Fixed random seeds in tests: [config/standards/general.md#L504](config/standards/general.md#L504)
- `G5.6` Parameter recovery tests: [config/standards/general.md#L505](config/standards/general.md#L505)
- `G5.6a` Tolerance in parameter recovery: [config/standards/general.md#L509](config/standards/general.md#L509)
- `G5.6b` Parameter recovery with multiple seeds: [config/standards/general.md#L512](config/standards/general.md#L512)
- `G5.7` Algorithm performance tests: [config/standards/general.md#L523](config/standards/general.md#L523)
- `G5.8` Edge condition tests: [config/standards/general.md#L528](config/standards/general.md#L528)
- `G5.8a` Zero-length data: [config/standards/general.md#L531](config/standards/general.md#L531)
- `G5.8b` Unsupported data types: [config/standards/general.md#L532](config/standards/general.md#L532)
- `G5.8c` All-missing or constant fields: [config/standards/general.md#L534](config/standards/general.md#L534)
- `G5.8d` Data outside algorithm scope: [config/standards/general.md#L536](config/standards/general.md#L536)
- `G5.9` Noise susceptibility tests: [config/standards/general.md#L539](config/standards/general.md#L539)
- `G5.9a` Trivial noise: [config/standards/general.md#L541](config/standards/general.md#L541)
- `G5.9b` Different random seeds or initial conditions: [config/standards/general.md#L544](config/standards/general.md#L544)
- `G5.10` Running extended tests: [config/standards/general.md#L556](config/standards/general.md#L556)
- `G5.11` Downloadable data for extended tests: [config/standards/general.md#L565](config/standards/general.md#L565)
- `G5.11a` Skipping tests after failed downloads: [config/standards/general.md#L568](config/standards/general.md#L568)
- `G5.12` Requirements for extended tests: [config/standards/general.md#L571](config/standards/general.md#L571)

### Feature rows

No feature rows.

## G code

- id: `general_code`
- chapter: General Standards for Statistical Software (`general`)
- sections: G2 Input Structures, G3 Algorithms, G4 Output Structures

### Standards

- `G2.0` Input lengths: [config/standards/general.md#L183](config/standards/general.md#L183)
- `G2.0a` Documented input lengths: [config/standards/general.md#L186](config/standards/general.md#L186)
- `G2.1` Input types: [config/standards/general.md#L188](config/standards/general.md#L188)
- `G2.1a` Documented input types: [config/standards/general.md#L190](config/standards/general.md#L190)
- `G2.2` Restriction of multivariate input: [config/standards/general.md#L192](config/standards/general.md#L192)
- `G2.3` Univariate character input: [config/standards/general.md#L194](config/standards/general.md#L194)
- `G2.3a` Fixed-option argument check: [config/standards/general.md#L195](config/standards/general.md#L195)
- `G2.3b` Case handling of character input: [config/standards/general.md#L198](config/standards/general.md#L198)
- `G2.4` Type conversion routines: [config/standards/general.md#L202](config/standards/general.md#L202)
- `G2.4a` Conversion to integer: [config/standards/general.md#L204](config/standards/general.md#L204)
- `G2.4b` Conversion to continuous: [config/standards/general.md#L205](config/standards/general.md#L205)
- `G2.4c` Conversion to character: [config/standards/general.md#L207](config/standards/general.md#L207)
- `G2.4d` Conversion to categorical: [config/standards/general.md#L209](config/standards/general.md#L209)
- `G2.4e` Conversion from categorical: [config/standards/general.md#L210](config/standards/general.md#L210)
- `G2.5` Ordering of categorical input: [config/standards/general.md#L212](config/standards/general.md#L212)
- `G2.6` Pre-processing of one-dimensional input: [config/standards/general.md#L225](config/standards/general.md#L225)
- `G2.7` Accepted tabular forms: [config/standards/general.md#L276](config/standards/general.md#L276)
- `G2.8` Conversion to a single internal type: [config/standards/general.md#L286](config/standards/general.md#L286)
- `G2.9` Diagnostics for type conversions: [config/standards/general.md#L289](config/standards/general.md#L289)
- `G2.10` Consistent column extraction: [config/standards/general.md#L349](config/standards/general.md#L349)
- `G2.11` Columns of non-standard types: [config/standards/general.md#L364](config/standards/general.md#L364)
- `G2.12` List columns: [config/standards/general.md#L369](config/standards/general.md#L369)
- `G2.13` Checks for missing data: [config/standards/general.md#L377](config/standards/general.md#L377)
- `G2.14` Options for handling missing data: [config/standards/general.md#L380](config/standards/general.md#L380)
- `G2.14a` Error on missing data: [config/standards/general.md#L383](config/standards/general.md#L383)
- `G2.14b` Ignore missing data with a warning: [config/standards/general.md#L384](config/standards/general.md#L384)
- `G2.14c` Impute missing values: [config/standards/general.md#L386](config/standards/general.md#L386)
- `G2.15` Missing values in calls to other routines: [config/standards/general.md#L388](config/standards/general.md#L388)
- `G2.16` Handling undefined values: [config/standards/general.md#L392](config/standards/general.md#L392)
- `G3.0` Floating point equality comparison: [config/standards/general.md#L398](config/standards/general.md#L398)
- `G3.1` Choice of covariance algorithm: [config/standards/general.md#L422](config/standards/general.md#L422)
- `G3.1a` Documentation of covariance choice: [config/standards/general.md#L426](config/standards/general.md#L426)
- `G4.0` Output file suffixes: [config/standards/general.md#L443](config/standards/general.md#L443)

### Feature rows

No feature rows.

## EDA

- id: `eda`
- chapter: Exploratory Data Analysis and Summary Statistics (`eda`)
- sections: EA1 Documentation Standards, EA2 Input Data, EA3 Analytic Algorithms, EA4 Return Results / Output Data, EA5 Visualization and Summary Output, EA6 Testing

### Standards

- `EA1.0` Target audiences identified: [config/standards/eda.md#L83](config/standards/eda.md#L83)
- `EA1.1` Supported kinds of data: [config/standards/eda.md#L85](config/standards/eda.md#L85)
- `EA1.2` Questions the software explores: [config/standards/eda.md#L87](config/standards/eda.md#L87)
- `EA1.3` Accepted input per function: [config/standards/eda.md#L95](config/standards/eda.md#L95)
- `EA2.0` Index column system: [config/standards/eda.md#L117](config/standards/eda.md#L117)
- `EA2.1` Unique index values: [config/standards/eda.md#L120](config/standards/eda.md#L120)
- `EA2.2` Explicit index column identification: [config/standards/eda.md#L122](config/standards/eda.md#L122)
- `EA2.2a` Index identified by class: [config/standards/eda.md#L123](config/standards/eda.md#L123)
- `EA2.2b` Index identified by attribute: [config/standards/eda.md#L124](config/standards/eda.md#L124)
- `EA2.3` Joins without assumed column names: [config/standards/eda.md#L131](config/standards/eda.md#L131)
- `EA2.4` Explicit class for multi-table input: [config/standards/eda.md#L138](config/standards/eda.md#L138)
- `EA2.5` Index columns in every table: [config/standards/eda.md#L141](config/standards/eda.md#L141)
- `EA2.6` Vector data with extra attributes: [config/standards/eda.md#L154](config/standards/eda.md#L154)
- `EA3.0` Automated meta-level extraction: [config/standards/eda.md#L204](config/standards/eda.md#L204)
- `EA3.1` Standardised comparison of analyses: [config/standards/eda.md#L208](config/standards/eda.md#L208)
- `EA4.0` Consistent return types: [config/standards/eda.md#L218](config/standards/eda.md#L218)
- `EA4.1` Numeric precision control: [config/standards/eda.md#L224](config/standards/eda.md#L224)
- `EA4.2` Sensible default print and plot: [config/standards/eda.md#L226](config/standards/eda.md#L226)
- `EA5.0` Accessible graphical presentation: [config/standards/eda.md#L244](config/standards/eda.md#L244)
- `EA5.0a` Accessible default typeface sizes: [config/standards/eda.md#L247](config/standards/eda.md#L247)
- `EA5.0b` Accessible default colour schemes: [config/standards/eda.md#L249](config/standards/eda.md#L249)
- `EA5.1` Accessible typeface overrides: [config/standards/eda.md#L251](config/standards/eda.md#L251)
- `EA5.2` Explicit numeric formatting: [config/standards/eda.md#L257](config/standards/eda.md#L257)
- `EA5.3` Column types in summaries: [config/standards/eda.md#L261](config/standards/eda.md#L261)
- `EA5.4` Sensibly rounded plotted values: [config/standards/eda.md#L269](config/standards/eda.md#L269)
- `EA5.5` Units on all axes: [config/standards/eda.md#L271](config/standards/eda.md#L271)
- `EA5.6` Justified re-bundling of libraries: [config/standards/eda.md#L284](config/standards/eda.md#L284)
- `EA6.0` Tests of return values: [config/standards/eda.md#L293](config/standards/eda.md#L293)
- `EA6.0a` Tests of object classes and types: [config/standards/eda.md#L295](config/standards/eda.md#L295)
- `EA6.0b` Tests of tabular dimensions: [config/standards/eda.md#L296](config/standards/eda.md#L296)
- `EA6.0c` Tests of column names: [config/standards/eda.md#L297](config/standards/eda.md#L297)
- `EA6.0d` Tests of column types: [config/standards/eda.md#L298](config/standards/eda.md#L298)
- `EA6.0e` Tests of single values: [config/standards/eda.md#L300](config/standards/eda.md#L300)
- `EA6.1` Tests of graphical output: [config/standards/eda.md#L307](config/standards/eda.md#L307)

### Feature rows

No feature rows.

## Regression

- id: `regression`
- chapter: Regression and Supervised Learning (`regression`)
- sections: RE1 Input data structures and validation, RE2 Pre-processing and Variable Transformation, RE3 Algorithms, RE4 Return Results, RE5 Documentation, RE6 Visualization, RE7 Testing

### Standards

- `RE1.0` Symbolic model specification: [config/standards/regression.md#L77](config/standards/regression.md#L77)
- `RE1.1` Conversion to design matrix: [config/standards/regression.md#L81](config/standards/regression.md#L81)
- `RE1.2` Accepted predictor input types: [config/standards/regression.md#L88](config/standards/regression.md#L88)
- `RE1.3` Input metadata retained in outputs: [config/standards/regression.md#L96](config/standards/regression.md#L96)
- `RE1.3a` Documented loss of input information: [config/standards/regression.md#L101](config/standards/regression.md#L101)
- `RE1.4` Input assumptions and their violations: [config/standards/regression.md#L111](config/standards/regression.md#L111)
- `RE2.0` Documented, avoidable input transformations: [config/standards/regression.md#L118](config/standards/regression.md#L118)
- `RE2.1` Missing-value handling parameters: [config/standards/regression.md#L122](config/standards/regression.md#L122)
- `RE2.2` Missing predictor and response values: [config/standards/regression.md#L129](config/standards/regression.md#L129)
- `RE2.3` Centring and offset options: [config/standards/regression.md#L134](config/standards/regression.md#L134)
- `RE2.4` Perfect collinearity detection: [config/standards/regression.md#L139](config/standards/regression.md#L139)
- `RE2.4a` Collinearity among predictors: [config/standards/regression.md#L142](config/standards/regression.md#L142)
- `RE2.4b` Predictor–response collinearity: [config/standards/regression.md#L143](config/standards/regression.md#L143)
- `RE3.0` Non-convergence warnings: [config/standards/regression.md#L155](config/standards/regression.md#L155)
- `RE3.1` Suppressible convergence diagnostics: [config/standards/regression.md#L157](config/standards/regression.md#L157)
- `RE3.2` Default convergence thresholds: [config/standards/regression.md#L160](config/standards/regression.md#L160)
- `RE3.3` User-settable convergence thresholds: [config/standards/regression.md#L162](config/standards/regression.md#L162)
- `RE4.0` Returned model object: [config/standards/regression.md#L168](config/standards/regression.md#L168)
- `RE4.1` Unfitted model objects: [config/standards/regression.md#L172](config/standards/regression.md#L172)
- `RE4.2` Model coefficients: [config/standards/regression.md#L190](config/standards/regression.md#L190)
- `RE4.3` Coefficient confidence intervals: [config/standards/regression.md#L191](config/standards/regression.md#L191)
- `RE4.4` Model specification: [config/standards/regression.md#L193](config/standards/regression.md#L193)
- `RE4.5` Number of observations: [config/standards/regression.md#L195](config/standards/regression.md#L195)
- `RE4.6` Parameter variance-covariance matrix: [config/standards/regression.md#L197](config/standards/regression.md#L197)
- `RE4.7` Convergence statistics: [config/standards/regression.md#L199](config/standards/regression.md#L199)
- `RE4.8` Response variables and metadata: [config/standards/regression.md#L208](config/standards/regression.md#L208)
- `RE4.9` Modelled response values: [config/standards/regression.md#L210](config/standards/regression.md#L210)
- `RE4.10` Model residuals: [config/standards/regression.md#L211](config/standards/regression.md#L211)
- `RE4.11` Goodness-of-fit statistics: [config/standards/regression.md#L214](config/standards/regression.md#L214)
- `RE4.12` Input transformation functions: [config/standards/regression.md#L216](config/standards/regression.md#L216)
- `RE4.13` Predictor variables and metadata: [config/standards/regression.md#L222](config/standards/regression.md#L222)
- `RE4.14` Extrapolation and forecast errors: [config/standards/regression.md#L236](config/standards/regression.md#L236)
- `RE4.15` Error growth with forecast horizon: [config/standards/regression.md#L238](config/standards/regression.md#L238)
- `RE4.16` Prediction for new groups: [config/standards/regression.md#L246](config/standards/regression.md#L246)
- `RE4.17` Default printed model summary: [config/standards/regression.md#L252](config/standards/regression.md#L252)
- `RE4.18` Separate summary functions: [config/standards/regression.md#L255](config/standards/regression.md#L255)
- `RE5.0` Scaling with input data size: [config/standards/regression.md#L267](config/standards/regression.md#L267)
- `RE6.0` Default model plot: [config/standards/regression.md#L273](config/standards/regression.md#L273)
- `RE6.1` Conventional plot call redirection: [config/standards/regression.md#L277](config/standards/regression.md#L277)
- `RE6.2` Plot of fitted values: [config/standards/regression.md#L282](config/standards/regression.md#L282)
- `RE6.3` Visual distinction of forecasts: [config/standards/regression.md#L289](config/standards/regression.md#L289)
- `RE7.0` Exact relationships among predictors: [config/standards/regression.md#L300](config/standards/regression.md#L300)
- `RE7.0a` Rejection of noiseless input: [config/standards/regression.md#L302](config/standards/regression.md#L302)
- `RE7.1` Exact predictor–response relationships: [config/standards/regression.md#L304](config/standards/regression.md#L304)
- `RE7.1a` Fitting speed on noiseless data: [config/standards/regression.md#L306](config/standards/regression.md#L306)
- `RE7.2` Tests of retained input names: [config/standards/regression.md#L314](config/standards/regression.md#L314)
- `RE7.3` Tests of model accessors: [config/standards/regression.md#L316](config/standards/regression.md#L316)
- `RE7.4` Tests of forecast error growth: [config/standards/regression.md#L319](config/standards/regression.md#L319)

### Feature rows

No feature rows.

## UL

- id: `unsupervised`
- chapter: Dimensionality Reduction, Clustering, and Unsupervised Learning (`unsupervised`)
- sections: UL1 Input Data Structures and Validation, UL2 Pre-processing and Variable Transformation, UL3 Algorithms, UL4 Return Results, UL5 Documentation, UL6 Visualization, UL7 Testing

### Standards

- `UL1.0` Documented input data formats: [config/standards/unsupervised.md#L52](config/standards/unsupervised.md#L52)
- `UL1.1` Input data form assertions: [config/standards/unsupervised.md#L58](config/standards/unsupervised.md#L58)
- `UL1.2` Default row and column names: [config/standards/unsupervised.md#L76](config/standards/unsupervised.md#L76)
- `UL1.3` Input metadata carried to outputs: [config/standards/unsupervised.md#L134](config/standards/unsupervised.md#L134)
- `UL1.3a` Untransferred input information documented: [config/standards/unsupervised.md#L138](config/standards/unsupervised.md#L138)
- `UL1.4` Documented input data assumptions: [config/standards/unsupervised.md#L164](config/standards/unsupervised.md#L164)
- `UL1.4a` Differently scaled input components: [config/standards/unsupervised.md#L169](config/standards/unsupervised.md#L169)
- `UL1.4b` Justified scaling in examples: [config/standards/unsupervised.md#L173](config/standards/unsupervised.md#L173)
- `UL2.0` Diagnosing assumption violations: [config/standards/unsupervised.md#L180](config/standards/unsupervised.md#L180)
- `UL2.1` Documented input transformations: [config/standards/unsupervised.md#L191](config/standards/unsupervised.md#L191)
- `UL2.2` Missing value handling parameters: [config/standards/unsupervised.md#L195](config/standards/unsupervised.md#L195)
- `UL2.3` Collinearity checks: [config/standards/unsupervised.md#L203](config/standards/unsupervised.md#L203)
- `UL3.0` Labels by decreasing group size: [config/standards/unsupervised.md#L211](config/standards/unsupervised.md#L211)
- `UL3.1` Dimensions by decreasing importance: [config/standards/unsupervised.md#L230](config/standards/unsupervised.md#L230)
- `UL3.2` Case labelling parameter: [config/standards/unsupervised.md#L247](config/standards/unsupervised.md#L247)
- `UL3.3` Prediction for new data: [config/standards/unsupervised.md#L254](config/standards/unsupervised.md#L254)
- `UL3.4` Within- and between-group statistics: [config/standards/unsupervised.md#L308](config/standards/unsupervised.md#L308)
- `UL4.0` Model object returned: [config/standards/unsupervised.md#L352](config/standards/unsupervised.md#L352)
- `UL4.1` Model objects without fitting: [config/standards/unsupervised.md#L355](config/standards/unsupervised.md#L355)
- `UL4.2` Control parameters in return object: [config/standards/unsupervised.md#L359](config/standards/unsupervised.md#L359)
- `UL4.3` Printed model summary: [config/standards/unsupervised.md#L365](config/standards/unsupervised.md#L365)
- `UL4.3a` Restricted printed rows: [config/standards/unsupervised.md#L370](config/standards/unsupervised.md#L370)
- `UL4.4` Model summary statistics: [config/standards/unsupervised.md#L386](config/standards/unsupervised.md#L386)
- `UL6.0` Default plots for results: [config/standards/unsupervised.md#L396](config/standards/unsupervised.md#L396)
- `UL6.1` Plotting entry point on class: [config/standards/unsupervised.md#L401](config/standards/unsupervised.md#L401)
- `UL6.2` Readable plot labels: [config/standards/unsupervised.md#L406](config/standards/unsupervised.md#L406)
- `UL7.0` Tests rejecting inappropriate input: [config/standards/unsupervised.md#L417](config/standards/unsupervised.md#L417)
- `UL7.1` Tests of assumption violations: [config/standards/unsupervised.md#L426](config/standards/unsupervised.md#L426)
- `UL7.2` Tests of label ordering: [config/standards/unsupervised.md#L436](config/standards/unsupervised.md#L436)
- `UL7.3` Tests of label propagation: [config/standards/unsupervised.md#L438](config/standards/unsupervised.md#L438)
- `UL7.4` Tests of prediction efficiency: [config/standards/unsupervised.md#L445](config/standards/unsupervised.md#L445)
- `UL7.5` Tests of batch processing: [config/standards/unsupervised.md#L453](config/standards/unsupervised.md#L453)
- `UL7.5a` Batch and direct results agree: [config/standards/unsupervised.md#L455](config/standards/unsupervised.md#L455)

### Feature rows

No feature rows.

## Data preparation

- id: `data_preparation`
- chapter: QPDA Standards for Quantitative Proteomics Downstream Analysis (`qp`)
- sections: QP1 IO, QP2 Filtering, QP3 Normalisation, QP4 Summarisation

### Standards

- `QP1.0` Recorded input provenance: [config/standards/qp.md#L13](config/standards/qp.md#L13)
- `QP2.0` Filtering without group labels, or with their effect accounted for: [config/standards/qp.md#L22](config/standards/qp.md#L22)
- `QP2.1` Record of filtered data: [config/standards/qp.md#L27](config/standards/qp.md#L27)
- `QP3.0` Retention of unnormalised values: [config/standards/qp.md#L36](config/standards/qp.md#L36)
- `QP4.0` Traceability of protein summaries: [config/standards/qp.md#L45](config/standards/qp.md#L45)

### Feature rows

#### QP1 IO

- reads DIA-NN output
    - Scope. Imports quantification tables produced by DIA-NN.
- reads MaxQuant output
    - Scope. Imports quantification tables produced by MaxQuant.
- reads FragPipe output
    - Scope. Imports quantification tables produced by FragPipe.
- reads Spectronaut output
    - Scope. Imports quantification tables produced by Spectronaut.
- reads AlphaDIA output
    - Scope. Imports quantification tables produced by AlphaDIA.
- reads AlphaPept output
    - Scope. Imports quantification tables produced by AlphaPept.
- reads Sage output
    - Scope. Imports label-free or isobaric quantification tables produced by Sage.
- reads Proline output
    - Scope. Imports proteomics quantification tables produced by Proline.
- reads a generic long or wide table
    - Scope. Imports a user-supplied long or wide quantification table through a documented entry point.
- writes an analysis-ready container (e.g. SummarizedExperiment, AnnData)
    - Scope. Writes measurements and their sample and feature metadata to a container usable for downstream analysis.
- reads MSstats-format tables or objects
    - Scope. Reads quantification tables in MSstats input format, or summarised MSstats or MSstatsTMT objects.
- reads mzTab
    - Scope. Reads quantification results from mzTab files.
- reads Proteome Discoverer output
    - Scope. Reads Proteome Discoverer result tables.
- reads PEAKS output
    - Scope. Reads PEAKS result tables.
- writes result tables (CSV/TSV or Excel)
    - Scope. Writes results as delimited text files or spreadsheets.
- reads back a saved analysis container (e.g. MSnSet, MuData)
    - Scope. Reloads a dataset the tool saved earlier, with its measurements and annotations.

#### QP2 Filtering

- filter by q-value or score
    - Scope. Removes identifications or values that fail a q-value or score threshold.
- filter by number of peptides per protein
    - Scope. Drops proteins with fewer than a specified number of supporting peptides.
- filter by detection count across all samples
    - Scope. Keeps features that meet a detection count across all samples.
- filter by detection count per group
    - Scope. Keeps features according to a detection count calculated within experimental groups.
- filter by counts or proportions of selected quantification-status tags
    - Scope. Filters features by the number or fraction of entries carrying selected quantification statuses.
- filter samples by number or fraction of detected features
    - Scope. Removes samples with too few observed features or too low a fraction of observed features.
- removal of contaminants and decoys
    - Scope. Removes contaminant and decoy entries, e.g. by identifier pattern or flag.
- filter samples or features by metadata or an identifier list
    - Scope. Keeps or removes samples or features by annotation values or a supplied list of identifiers.
- exclusion of shared or non-proteotypic peptides
    - Scope. Excludes peptides or precursors that map to more than one protein or protein group.
- precursor isolation-purity filter (isobaric labelling)
    - Scope. Removes isobaric-labelling spectra whose precursor isolation purity is below a threshold.
- automatic sample-outlier detection and removal
    - Scope. Flags samples as outliers from quality metrics and removes them from the analysis.
- minimum-intensity threshold (values below set to missing)
    - Scope. Sets intensities below a threshold to missing.

#### QP3 Normalisation

- choice among several normalisation methods
    - Scope. Lets users select among multiple intensity normalisation methods.
- median or mean centring
    - Scope. Aligns sample intensities by centring on a sample median or mean.
    - PSI draft terms. MedianNormalization (narrower, psi-quant-overlap/RBx3Oppmxn3O07v27WaAHaS)
- quantile normalisation
    - Scope. Aligns empirical intensity distributions across samples by quantile.
    - PSI draft terms. QuantileNormalization (exact, psi-quant-overlap/R7zVPf1XaKHnmRHIF9FnYL2)
- variance-stabilising normalisation
    - Scope. Applies a normalisation transformation intended to reduce the dependence of variance on mean intensity.
- robust scaling (e.g. z-score with robust estimators)
    - Scope. Scales intensities using robust estimates of location or spread.
- cyclic LOESS normalisation
    - Scope. Uses cyclic local regression to reduce intensity-dependent differences between samples.
- column-sum (total-abundance) scaling
    - Scope. Scales sample abundances using the sum of their measured intensities.
- normalisation within groups (uses group labels)
    - Scope. Normalises samples within each experimental group, using the group labels.
- normalisation to reference or spike-in features (internal standards, external calibrants)
    - Scope. Scales samples using features of known or assumed constant abundance, such as internal standards or spike-in calibrants.
- adjustment of PTM-site intensities by their parent protein
    - Scope. Corrects modified-site intensities for changes in the abundance of their parent protein.

#### QP4 Summarisation

- sum or top-N
    - Scope. Summarises input intensities by summing them or aggregating the N highest-intensity inputs.
    - PSI draft terms. TopNAggregation (narrower, psi-quant-overlap/R7hfEqMI8bmmgJbQqdTrBx2)
- median polish or Tukey's median polish
    - Scope. Uses Tukey’s median polish to summarise peptide-level measurements into protein abundances.
    - PSI draft terms. MedianPolishAggregation (exact, psi-quant-overlap/R52OG1mpHsIeH7tjw2Fbl5)
- MaxLFQ
    - Scope. Summarises peptide intensities into protein abundances using MaxLFQ.
    - PSI draft terms. MaxLFQ (exact, psi-quant-overlap/R8Y2pCA0SWM8tL7WuES2vzl)
- robust linear model per protein
    - Scope. Fits a robust linear model per protein to summarise its peptide measurements.
- peptide-level model without summarisation
    - Scope. Fits a model to peptide-level measurements directly, without first rolling them up to protein intensities.
- iterative proportional redistribution of shared peptide intensities
    - Scope. Iteratively apportions a shared peptide's intensity between candidate proteins in proportion to their estimated abundances.
- arithmetic mean of all eligible peptide intensities
    - Scope. Averages eligible peptide intensities within each protein and sample.
- summarisation using group labels
    - Scope. Rolls peptide values up to proteins using the group labels, e.g. separately per condition.
- median of peptide or precursor intensities
    - Scope. Takes the median of a protein's peptide or precursor intensities per sample.
- directLFQ
    - Scope. Summarises peptide intensities into protein abundances using directLFQ.
- iBAQ
    - Scope. Divides the summed protein intensity by the number of theoretically observable peptides (intensity-based absolute quantification).
- protein quantities taken from the quantification software (no roll-up)
    - Scope. Uses the protein quantities reported by the quantification software instead of summarising peptides itself.
- summarisation to PTM sites
    - Scope. Summarises peptide or precursor intensities to modification sites.

## Statistical model

- id: `statistical_model`
- chapter: QPDA Standards for Quantitative Proteomics Downstream Analysis (`qp`)
- sections: QP5 Missing values, QP6 Technical effects, QP7 Differential expression

### Standards

- `QP5.0` Imputation without group labels, or with their effect accounted for: [config/standards/qp.md#L54](config/standards/qp.md#L54)
- `QP5.1` Identification of imputed values: [config/standards/qp.md#L59](config/standards/qp.md#L59)
- `QP6.0` Preservation of biological differences: [config/standards/qp.md#L68](config/standards/qp.md#L68)
- `QP6.1` Retention of uncorrected values: [config/standards/qp.md#L73](config/standards/qp.md#L73)
- `QP7.0` Controlled multiple testing and documented influence of imputation: [config/standards/qp.md#L82](config/standards/qp.md#L82)
- `QP7.1` Traceability of model results: [config/standards/qp.md#L87](config/standards/qp.md#L87)
- `QP7.2` Calibrated and reported uncertainty: [config/standards/qp.md#L91](config/standards/qp.md#L91)

### Feature rows

#### QP5 Missing values

- matrix imputation
    - Scope. Fills missing entries in a quantification matrix.
- left-censored imputation (e.g. down-shifted normal, minimum)
    - Scope. Replaces missing values using a method for low-abundance or below-detection measurements.
    - PSI draft terms. LeftCensoredImputationMethod (exact, psi-quant-overlap/ROk3ThkTn2sxTudwOifmuw)
- kNN or random-forest imputation
    - Scope. Estimates missing intensities using nearest neighbours or random forests.
    - PSI draft terms. KNNImputation (narrower, psi-quant-overlap/RDK3cUCH5ILtKVnYj5R7H9e)
- missingness-mechanism-specific imputation, chosen per value or per protein
    - Scope. Chooses an imputation method per value or protein using its inferred missingness mechanism.
- hierarchical or within-batch imputation
    - Scope. Uses a batch hierarchy or restricts imputation to observations within the same batch.
- model-based handling without an imputed matrix (e.g. hurdle model, probabilistic dropout)
    - Scope. Accounts for unobserved values within the statistical model without first filling the quantification matrix.
- constant (fixed-value) imputation
    - Scope. Fills missing intensities with a fixed value chosen by the user.
- denoising autoencoder imputation
    - Scope. Predicts missing intensities with an autoencoder trained to reconstruct inputs after corruption.
- variational autoencoder imputation
    - Scope. Predicts missing intensities by decoding a learned probabilistic representation of the data.
- collaborative filtering with sample and feature embeddings
    - Scope. Predicts missing intensities using embeddings of samples and measured features.
- feature mean or median imputation
    - Scope. Replaces a feature's missing values with the mean or median of its observed values.
- imputation within groups (uses group labels)
    - Scope. Imputes each group's missing values from that group's observed values.
- low-rank or likelihood-based matrix imputation (e.g. BPCA, SVD, EM)
    - Scope. Imputes from a low-rank or multivariate model of the whole matrix, e.g. Bayesian PCA, iterative SVD or maximum likelihood.
- multiple imputation (repeated draws, pooled)
    - Scope. Imputes several completed matrices and pools the results, so the uncertainty of the imputation enters the estimates.
- diagnostics of the missingness mechanism (e.g. MNAR vs MAR, detection limit)
    - Scope. Characterises why values are missing, e.g. by relating missingness to intensity or estimating a detection limit.
- benchmarking of imputation methods on masked values
    - Scope. Compares imputation methods by masking observed values and measuring the error of their imputation.

#### QP6 Technical effects

- technical effects handled as a corrected matrix
    - Scope. Produces an intensity matrix with estimated technical effects removed.
    - PSI draft terms. ComBatBatchCorrection (narrower, psi-quant-overlap/RC86bS8L2IAj4U98PQobInq), RemoveBatchEffectBatchCorrection (narrower, psi-quant-overlap/RCYZfRsglQdx7L3yOalwUQO)
- technical effects handled as a model term
    - Scope. Accounts for a technical factor as a covariate or blocking term in the model used for inference.
- run-order drift correction
    - Scope. Uses acquisition order or time to estimate and correct systematic signal drift.
- assessment of technical effects (e.g. PC regression, null-split check)
    - Scope. Measures how much technical factors explain the data, before or after a correction.
- internal reference scaling across isobaric plexes (IRS)
    - Scope. Aligns isobaric-labelling plexes through a reference channel shared by all plexes.

#### QP7 Differential expression

- differential-expression testing
    - Scope. Tests abundance differences between experimental conditions or contrasts.
- moderated t-test (limma or equivalent)
    - Scope. Tests a contrast with a t-statistic whose residual variance estimate is moderated across features.
- linear or mixed-effects models
    - Scope. Fits a linear or mixed-effects model to estimate abundance changes.
- peptide-level models
    - Scope. Estimates differential abundance using a model of peptide-level measurements.
- Bayesian models
    - Scope. Uses a Bayesian statistical model for differential-abundance inference.
- Unmoderated two-sample t-tests (Student and Welch)
    - Scope. Offers Student or Welch two-sample t-tests using the observed variance estimates.
- Omnibus ANOVA-style test
    - Scope. Uses an omnibus F test to assess a difference across several conditions.
- p-value pushing to limit the influence of imputed values per comparison
    - Scope. Sets the p-value to 1 when too few values in the compared conditions were observed.
- permutation tests (label permutation)
    - Scope. Tests differences against a null distribution obtained by permuting the sample labels.
- empirical-null or permutation-based FDR
    - Scope. Estimates false discovery rates from an empirical null distribution, e.g. from permutations or the observed statistics.
- rank-based or robust tests (e.g. Wilcoxon, robust regression)
    - Scope. Uses rank-based tests or robust regression that down-weights outlying values.
- time-course models (e.g. splines, group × time)
    - Scope. Models changes over time, e.g. with splines or group-by-time interactions.

## Use and tracing

- id: `use_and_tracing`
- chapter: QPDA Standards for Quantitative Proteomics Downstream Analysis (`qp`)
- sections: QP8 Transparency, QP9 Workflow, QP10 UI

### Standards

- `QP8.0` Recorded history of each value: [config/standards/qp.md#L101](config/standards/qp.md#L101)
- `QP8.1` Record of processing steps: [config/standards/qp.md#L105](config/standards/qp.md#L105)
- `QP9.0` Record of versions, parameters and seeds: [config/standards/qp.md#L114](config/standards/qp.md#L114)
- `QP10.0` Reuse of interface settings: [config/standards/qp.md#L123](config/standards/qp.md#L123)

### Feature rows

#### QP8 Transparency

- per-value filtering and imputation provenance
    - Scope. Records which individual values were removed or imputed during processing.
- automated per-step visual QC
    - Scope. Automatically generates visual quality checks for individual processing steps.
- analysis report (HTML or PDF)
    - Scope. Produces a human-readable analysis report in HTML or PDF.
- retention of intermediate dataset versions
    - Scope. Saves intermediate datasets so users can inspect earlier processing steps.
- machine-readable processing record (steps, parameters, versions)
    - Scope. Records the steps, their parameters and the software versions in a machine-readable file kept with the results.
- stored per-sample normalisation factors
    - Scope. Keeps the factor or offset that normalisation applied to each sample.

#### QP9 Workflow

- full run without interaction, from a configuration file
    - Scope. Runs the full analysis non-interactively from a configuration file.
- container image (Docker, Apptainer)
    - Scope. Provides a container image for running the analysis with Docker or Apptainer.
- pre-execution parameter validation
    - Scope. Checks analysis parameters before processing begins.
- re-entry or restart from any step
    - Scope. Restarts or re-enters the workflow from an intermediate step.
- workflow manager integration (Nextflow, Snakemake)
    - Scope. Provides integration with a workflow manager such as Nextflow or Snakemake.
- end-to-end example notebooks or vignettes
    - Scope. Provides worked analyses from input to results as notebooks or vignettes.
- replay of a recorded analysis
    - Scope. Reruns a recorded analysis from its stored record, e.g. after changing a setting.
- recorded software environment (e.g. renv lockfile)
    - Scope. Records the software environment used, e.g. as a lockfile or environment export.

#### QP10 UI

- graphical configuration
    - Scope. Lets users configure analysis settings through a graphical interface.
- web application
    - Scope. Provides a browser-based interface to the analysis tool.
- interactive result exploration
    - Scope. Lets users interactively inspect analysis results.
