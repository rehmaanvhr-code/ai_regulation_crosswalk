# Obligations for case: fraud_detection

Real time transaction scoring that blocks or holds card payments suspected to be fraudulent.

Inputs: use case fraud, data types personal, transactional, decision impact medium, regions canada, us, generative False.

## Frameworks in scope

Canada AIDA (Bill C-27, Part 3) (proposed law). The Artificial Intelligence and Data Act was introduced in 2022 as part of Bill C-27 and died on the order paper when Parliament was prorogued in January 2025. Included here because it shaped Canadian expectations and because a successor bill is widely expected. Treat all references as the last published draft and companion document.

NIST AI RMF 1.0 (2023) (voluntary framework). Voluntary. Organised into four functions: Govern, Map, Measure, Manage. The Generative AI Profile (NIST AI 600 1, 2024) adds actions for generative systems.

ISO/IEC 42001:2023 (certifiable standard). AI management system standard. Clauses 4 to 10 set the management system, Annex A lists controls, Annex B gives implementation guidance.

OSFI Guideline E-23 Model Risk Management (2025) (regulatory guideline). Applies to federally regulated financial institutions in Canada from May 2027. Expands the 2017 version to cover all models including AI and machine learning, and introduces a model lifecycle with risk based intensity.

Colorado ADMT Act (SB 26-189) (law). Signed 14 May 2026 and effective 1 January 2027. Repeals and replaces the Colorado AI Act (SB 24-205), which never took effect. Covers developers and deployers of automated decision making technology used in consequential decisions. Built on notice, explanation and human review. The duty of care, impact assessments and risk management programme of the 2024 act are gone. Enforced by the Attorney General only.

## Coverage by theme

| Theme | aida | colorado_ai_act | iso_42001 | nist_ai_rmf | osfi_e23 |
|---|---|---|---|---|---|
| Accountability and governance roles | recommended | no | required | recommended | required |
| Bias and fairness testing | required | no | recommended | recommended | recommended |
| Data governance and quality | required | recommended | required | recommended | required |
| Technical documentation and model cards | required | required | required | recommended | required |
| Human oversight | recommended | required | required | recommended | recommended |
| Incident reporting | required | no | recommended | recommended | recommended |
| Post deployment monitoring | required | no | required | recommended | required |
| Record keeping and logging | required | required | required | recommended | required |
| Risk classification and scoping | required | required | required | recommended | required |
| Third party and vendor management | no | required | required | recommended | required |
| Transparency to affected persons | required | required | required | recommended | recommended |

## Obligations

### Risk classification and scoping

Canada AIDA (Bill C-27, Part 3) (required, s. 7 and proposed regulations on high impact systems): Assess whether the system is a high impact system under the regulations. The companion document named decisions about services, employment and credit.

NIST AI RMF 1.0 (2023) (recommended, Map 1.1 to Map 1.5): Establish context, intended purpose and the level of risk the organisation is willing to tolerate.

ISO/IEC 42001:2023 (required, Clause 6.1.2 and A.5 AI system impact assessment): Run an AI risk assessment and an impact assessment proportionate to the system.

OSFI Guideline E-23 Model Risk Management (2025) (required, Section 2 model risk rating): Assign a model risk rating that drives the intensity of validation and monitoring.

Colorado ADMT Act (SB 26-189) (required, SB 26-189, definition of covered ADMT): Determine if the system is automated decision making technology used in a consequential decision in a covered domain.

### Data governance and quality

Canada AIDA (Bill C-27, Part 3) (required, s. 6 anonymised data; s. 8 measures to identify and mitigate risk): Establish measures for how anonymised data is used and mitigate risks of harm and biased output.

NIST AI RMF 1.0 (2023) (recommended, Map 2.3, Measure 2.1, Measure 2.2): Document data provenance, representativeness and test set independence.

ISO/IEC 42001:2023 (required, A.7 data for AI systems): Controls on data acquisition, quality, provenance and preparation.

OSFI Guideline E-23 Model Risk Management (2025) (required, Section 3 model lifecycle: data): Data used in models must be fit for purpose, traceable and controlled; expectations scale with model risk.

Colorado ADMT Act (SB 26-189) (recommended, SB 26-189, developer disclosures): Developers must disclose the categories of personal data used in training. There is no data quality standard.

### Technical documentation and model cards

Canada AIDA (Bill C-27, Part 3) (required, s. 11 record keeping and s. 12 publication of plain language description): Keep records of mitigation measures and publish a plain language description of a high impact system.

NIST AI RMF 1.0 (2023) (recommended, Govern 1.4, Map 3.4, Measure 2.8): Document the system, its intended uses and evaluation methods; model cards and datasheets are named practices.

ISO/IEC 42001:2023 (required, Clause 7.5 and A.6.2.7 documentation): Maintain documented information on the AI system through its lifecycle.

OSFI Guideline E-23 Model Risk Management (2025) (required, Section 3 model development and documentation): Model documentation must allow an independent party to understand and replicate the model.

Colorado ADMT Act (SB 26-189) (required, SB 26-189, developer disclosures): Developers must document intended use, known harmful uses, risks and limitations, and notify deployers of material updates.

### Human oversight

Canada AIDA (Bill C-27, Part 3) (recommended, Companion document on human oversight): The companion document listed human oversight among expected mitigation measures; the bill itself did not specify.

NIST AI RMF 1.0 (2023) (recommended, Govern 3.2, Manage 2.2): Define roles for human oversight and mechanisms to override or decommission.

ISO/IEC 42001:2023 (required, A.9.3 and B.9.3 responsible use, human oversight): Determine where human oversight is needed and how it is exercised.

OSFI Guideline E-23 Model Risk Management (2025) (recommended, Section 3 model use and ongoing management): Model users must understand model limits and have procedures for override when outputs are unreliable.

Colorado ADMT Act (SB 26-189) (required, SB 26-189, consumer rights): Consumers can ask for human review and reconsideration where commercially reasonable, by a trained person with authority to override. Developers must give deployers instructions for meaningful human oversight.

### Transparency to affected persons

Canada AIDA (Bill C-27, Part 3) (required, s. 12 plain language description): Publish a plain language description of how the system is used and the decisions it makes.

NIST AI RMF 1.0 (2023) (recommended, Measure 2.8, Measure 2.9): Transparency and explainability are listed trustworthiness characteristics to be measured.

ISO/IEC 42001:2023 (required, A.8 information for interested parties): Provide information on the AI system to users and affected parties.

OSFI Guideline E-23 Model Risk Management (2025) (recommended, Section 3 model use): Explainability expectations rise with model risk, but the guideline speaks to internal users rather than customers.

Colorado ADMT Act (SB 26-189) (required, SB 26-189, deployer notices): Deployers must give notice before covered ADMT is used in a consequential decision and a plain language explanation within 30 days of an adverse outcome.

### Bias and fairness testing

Canada AIDA (Bill C-27, Part 3) (required, s. 8 and definition of biased output in s. 5): Establish measures to identify, assess and mitigate risks of biased output.

NIST AI RMF 1.0 (2023) (recommended, Measure 2.11): Fairness and bias are evaluated and results documented.

ISO/IEC 42001:2023 (recommended, A.5.4 and B.5.4 impact assessment on individuals and groups): Assess impacts on individuals and groups including fairness.

OSFI Guideline E-23 Model Risk Management (2025) (recommended, Section 3 validation and Annex on AI/ML): Validation should test for unintended bias where models affect customers; expectations align with conduct obligations.

Colorado ADMT Act (SB 26-189): not addressed. The duty of care against algorithmic discrimination and the impact assessment in SB 24-205 were removed.

### Post deployment monitoring

Canada AIDA (Bill C-27, Part 3) (required, s. 9 monitoring of mitigation measures): Monitor compliance with mitigation measures and their effectiveness.

NIST AI RMF 1.0 (2023) (recommended, Manage 4.1, Measure 3.1): Monitor deployed systems and track risks over time.

ISO/IEC 42001:2023 (required, Clause 9.1 and A.6.2.6 operation and monitoring): Monitor, measure and evaluate AI system performance in operation.

OSFI Guideline E-23 Model Risk Management (2025) (required, Section 3 model monitoring): Ongoing monitoring with thresholds and escalation, frequency set by model risk rating.

Colorado ADMT Act (SB 26-189): not addressed. The annual review went with the impact assessment. No monitoring duty remains.

### Incident reporting

Canada AIDA (Bill C-27, Part 3) (required, s. 12 notification of material harm): Notify the Minister as soon as feasible if use of the system results or is likely to result in material harm.

NIST AI RMF 1.0 (2023) (recommended, Manage 4.3, Govern 4.3): Processes for incident response and sharing incident information.

ISO/IEC 42001:2023 (recommended, Clause 10.2 and A.6.2.8 event logging): Treat AI incidents as nonconformities and keep event logs.

OSFI Guideline E-23 Model Risk Management (2025) (recommended, Section 4 governance and escalation): Escalate model failures internally; regulatory reporting flows through existing OSFI incident expectations.

Colorado ADMT Act (SB 26-189): not addressed. The duty to notify the Attorney General of algorithmic discrimination was part of the repealed act and does not appear in summaries of the replacement.

### Third party and vendor management

Canada AIDA (Bill C-27, Part 3): not addressed. The draft placed obligations on whoever makes the system available or manages its operation, without a separate vendor regime.

NIST AI RMF 1.0 (2023) (recommended, Govern 6.1, Govern 6.2, Map 4.1): Policies for third party software, data and models, including contingency when they fail.

ISO/IEC 42001:2023 (required, A.10 third party and customer relationships): Allocate responsibilities with suppliers and ensure supplier processes meet the organisation's requirements.

OSFI Guideline E-23 Model Risk Management (2025) (required, Section 3 and link to Guideline B-10): Vendor and open source models are in scope; institutions remain accountable for validation and monitoring.

Colorado ADMT Act (SB 26-189) (required, SB 26-189, developer disclosures): Developers must furnish deployers with documentation and oversight instructions and tell them about material updates.

### Record keeping and logging

Canada AIDA (Bill C-27, Part 3) (required, s. 10 and s. 11): Keep records of the assessment, mitigation measures and monitoring.

NIST AI RMF 1.0 (2023) (recommended, Govern 1.5, Measure 2.1): Keep records of risk management decisions and evaluation results.

ISO/IEC 42001:2023 (required, Clause 7.5.3 and A.6.2.8): Control documented information and log events through operation.

OSFI Guideline E-23 Model Risk Management (2025) (required, Section 4 model inventory): Maintain an enterprise model inventory with status, rating and ownership.

Colorado ADMT Act (SB 26-189) (required, SB 26-189, record retention): Developers and deployers keep records for at least three years.

### Accountability and governance roles

Canada AIDA (Bill C-27, Part 3) (recommended, Companion document on accountability framework): An accountability framework with roles, training and policies was expected to be set by regulation.

NIST AI RMF 1.0 (2023) (recommended, Govern 1.1 to Govern 2.2): Policies, roles and senior accountability for AI risk.

ISO/IEC 42001:2023 (required, Clause 5 leadership, A.3 internal organisation): Top management commitment, policy and defined roles.

OSFI Guideline E-23 Model Risk Management (2025) (required, Section 4 governance framework): Senior management owns the model risk framework; independent review function; clear model owner, developer, validator roles.

Colorado ADMT Act (SB 26-189): not addressed. The risk management policy and programme required by SB 24-205 were removed.
