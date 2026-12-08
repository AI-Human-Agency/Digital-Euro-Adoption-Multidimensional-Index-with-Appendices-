# Digital Euro Adoption: Building a Multidimensional Index to Measure Comparative Adoption Readiness Across the Eurozone

**Antoine Cerqueira Da Costa**
B.A. dissertation in Political Science, European School of Political and Social Sciences (ESPOL), Lille Catholic University
Supervisor: Raymond Boadi Frempong · April 2025

## Abstract

With the Eurozone racing toward the launch of the digital euro, adoption readiness remains largely overlooked. Considering the novel nature of retail central bank digital currency (rCBDC) research, no analysis has yet measured how Eurozone heterogeneity may affect key variables influencing rCBDC adoption. Using 17 variables grouped into four dimensions to generate scores, this paper develops an index measuring the comparative readiness of Eurozone member states. The results reveal that readiness is unevenly distributed across Eurozone members, with a ranking emerging independently of clear regional or economic patterns. The multidimensional structure of the index also reveals national and regional disparities that could affect the rollout of the digital euro. These imbalances indicate a gap between the willingness to adopt and the technical capability to support adoption within the Eurozone. Considering these results, the paper argues that for homogeneous adoption, existing asymmetries must be mitigated through targeted interventions across specific dimensions.

**Keywords:** retail CBDC, Eurozone, composite index, digital monetary innovation

## Contents

- [1. Introduction](#1-introduction)
- [2. Literature Review](#2-literature-review)
  - [2.1. Conceptual Framework: Design and Purpose of Central Bank Digital Currencies](#21-conceptual-framework-design-and-purpose-of-central-bank-digital-currencies)
  - [2.2. Identification of Variables Driving Retail CBDC Adoption](#22-identification-of-variables-driving-retail-cbdc-adoption)
  - [2.3. Research Gap: Adoption Readiness Measurement for the Digital Euro](#23-research-gap-adoption-readiness-measurement-for-the-digital-euro)
- [3. Theoretical Framework](#3-theoretical-framework)
- [4. Methodology](#4-methodology)
  - [4.1. Research Design](#41-research-design)
    - [4.1.1. Variable Selection Process](#411-variable-selection-process)
    - [4.1.2. Indicator Operationalization and Linkage](#412-indicator-operationalization-and-linkage)
  - [4.2. Data Sources](#42-data-sources)
    - [4.2.1. Data Selection, Verification, and Quality Procedure](#421-data-selection-verification-and-quality-procedure)
    - [4.2.2. Final Dataset Overview](#422-final-dataset-overview)
  - [4.3. Statistical Analysis Technique](#43-statistical-analysis-technique)
    - [4.3.1. Data Normalization Methodology](#431-data-normalization-methodology)
    - [4.3.2. Weighting Scheme](#432-weighting-scheme)
    - [4.3.3. Aggregation Method](#433-aggregation-method)
    - [4.3.4. Sensitivity Analysis Design](#434-sensitivity-analysis-design)
- [5. Results](#5-results)
  - [5.1. Overall Index Results: Score Distribution and Comparative Assessment](#51-overall-index-results-score-distribution-and-comparative-assessment)
  - [5.2. Sub-Index Analysis: Strengths and Weaknesses Across the Eurozone](#52-sub-index-analysis-strengths-and-weaknesses-across-the-eurozone)
    - [5.2.1. Dimension D1: Digital Readiness and Capabilities](#521-dimension-d1-digital-readiness-and-capabilities)
    - [5.2.2. Dimension D2: Access and Infrastructure](#522-dimension-d2-access-and-infrastructure)
    - [5.2.3. Dimension D3: Digital Behavior and Preferences](#523-dimension-d3-digital-behavior-and-preferences)
    - [5.2.4. Dimension D4: Security and Trust](#524-dimension-d4-security-and-trust)
  - [5.3. Sensitivity Analysis and Robustness Assessment](#53-sensitivity-analysis-and-robustness-assessment)
  - [5.4. Limitations](#54-limitations)
- [6. Conclusion](#6-conclusion)
- [References](#references)
- Appendices: [A. Tables](appendix/A-tables.md) · [B. Equations](appendix/B-equations.md) · [C. Datasheets](data/README.md) · [D. Visual Representations](appendix/D-visual-representations.md)

## 1. Introduction

In October 2020, The Bahamas launched the Sand Dollar, becoming the first state in the world to fully launch a retail central bank digital currency (rCBDC). This event marked a significant milestone in the evolution of digital payments and monetary systems. In the footsteps of the Caribbean archipelagic state, in the years that followed, numerous central banks followed through with launches, pilots, and investigations on the possibility of their respective digital currencies.

For context, a central bank digital currency (CBDC) is money in digital form issued and backed by a central bank (Náñez Alonso et al., 2021). It is a payment instrument, such as a banknote, but based on a digital infrastructure. Essentially, a CBDC is a digital extension of existing forms of central bank money, namely cash, denominated in the national unit of account (Dionysopoulos et al., 2023). Their design, functioning, and use can vary depending on whether they are retail (rCBDC) or wholesale (wCBDC) oriented. Among the 91 projects launched all around the world on varying forms of CBDCs, two of these projects are from the Eurozone (Mikhalev et al., 2021). These two wholesale and retail projects constitute the digital euro.

The digital euro was first introduced in a report published in 2020 by the European Central Bank (ECB, 2020), which aimed at gathering broad perspectives on the potential benefits and challenges of introducing a CBDC within the European Monetary Union. The report was soon followed by a public consultation that ran until January 2021 (European Central Bank, 2021), helping to shape the foundation for the ECB’s official launch of the “investigation phase” in July 2021 (Panetta, 2021). Since then, in October 2023, the ECB announced the transition to the “preparation phase.” This stage lasts two years and consists of finalizing the details of the digital euro, including its rulebook, potential providers, technical parameters, and digital currency design (European Parliament, 2024). As of mid-2025, halfway through this preparation phase, the ECB has announced that a final decision on whether to issue and launch the digital euro is expected by the end of 2025. However, the actual rollout will depend on the project’s technical readiness and its legal approval (European Central Bank, 2024). Considering this traction, the digital euro seems to have become a policy priority in the European Union (EU) sphere. Even if the issuance prospect seems positive, large-scale implementation and pilot testing of the digital euro remain contingent on the outcome of the EU legislative process. In June 2023, the European Commission published a legislative proposal (COM(2023)0369) for a regulation establishing the digital euro (European Commission, 2023b). Under the ordinary legislative procedure, the proposal was referred to the European Parliament, where the Committee on Economic and Monetary Affairs (ECON) was designated as the responsible body (European Parliament Committee on Economic and Monetary Affairs, 2023). After a first reading and amendments, trilogues were undertaken for internal negotiations between the European Council and the European Parliament (European Parliament, 2024).

Considering these ongoing legislative discussions and the progress over the design and features of the digital euro, questions about its potential adoption naturally emerge. As a currency relies on its widespread use to function, adoption is key for any CBDC project. In the case of rCBDC projects, this question of adoption readiness is often addressed through pilot testing, which allows for the exploration of cumulative adoption scenarios, public reactions, and usage patterns, among other valuable insights. However, for the digital euro, no wide-scale pilot testing can be conducted by the ECB until the proposed regulation is adopted and the whole EU legislative process is completed. The currency issuance must be backed by EU law to proceed with pilot testing. This situation restricts the ECB’s ability to conduct experimentation that could inform a digital euro’s potential issuance and adoption scenarios. While the ECB has proceeded with internal testing of prototypes and infrastructure, the measurement of prospective adoption thus remains limited.

Moreover, ensuring the adoption of an rCBDC within a monetary union such as the Eurozone is an unprecedented task that is bound to be complex. In the case of rCBDCs, adoption is determined by numerous variables, particularly volatile in a heterogeneous landscape such as the Eurozone. Eurozone members, which compose the future users of the digital euro, remain essentially different in their socioeconomic structure (Ampudia et al., 2018; Muriel, 2014). While the Monetary Union and EU law ensure a certain level of member state homogeneity, specific key differences still exist between member states. From macroeconomic factors such as divergent economic policies to microeconomic conditions at the national level, these differences are likely to influence the uptake of the digital euro and, in turn, affect the success of its rollout (Mooij, 2021). Given the plausible asymmetric distribution of these variables across the Eurozone, member states can expect to experience varying levels of adoption.

With these two important factors at hand—first, the current inability of European institutions to empirically test adoption readiness, and second, Eurozone socioeconomic differences that may affect key variables influencing rCBDC adoption—there is a clear need for further research in this area. Potential asymmetries across the Eurozone must first be identified and measured for an optimal rollout of the digital euro. This process is essential to theoretically assess where the digital euro is most likely to succeed and where it may face significant barriers to adoption. On this ground, this paper will aim to answer the following question:

> *How will the digital euro be adopted across Eurozone members?*

This paper looks to create an index measuring the adoption readiness of Eurozone members for the digital euro. The research begins with a literature review on rCBDC adoption to identify and select key variables relevant to the European context. These variables are then grouped into broader analytical dimensions and linked to empirically measurable indicators. Data are selected and normalized for cross-country comparability, and an equal weighting scheme is applied to maintain neutrality. Final scores are calculated using arithmetic means and tested for robustness. These quantitative results are then analyzed and compared across adoption prospects, identifying outliers and specific dimensions impacting adoption within the Eurozone context. The goal of this index does not revolve around worldwide comparison or absolute scores of rCBDC adoption but instead around shaping insights and comparison specifically for the case of the digital euro.

## 2. Literature Review

Two main research strands are particularly relevant in informing and supporting this study on digital euro adoption: first, the research landscape of central bank digital currencies and, most importantly, their retail counterpart (rCBDC); and second, the background on the variables influencing the adoption of retail CBDCs, particularly those relevant to the Eurozone context.

### 2.1. Conceptual Framework: Design and Purpose of Central Bank Digital Currencies

Research on CBDCs is a novel field that has rapidly expanded. The digitalization of payments and their ecosystems and, more precisely, research on CBDCs is embedded within broader research trends of digitalization of the economy. Since fintech, cryptocurrencies, and CBDCs emerged, the digital finance landscape has evolved unprecedentedly (Ozili, 2022). For CBDCs, such a rapid evolution has resulted in a significant misunderstanding of their function and role, particularly in comparison with other digital assets. CBDCs being issued, backed, and operated by monetary authorities, such as a central bank, are direct liabilities of the state and not private entities (De Sèze, 2023; Ozili, 2022). Although the design of its infrastructure can vary, the function of a CBDC remains a digital representation of physical money (Auer & Böhme, 2020; Shkliar, 2020). These tools can be seen as the 21st-century version of fiduciary money, aiming to reduce the costs of issuing and operating physical currency (Bordo, 2021).

Within the CBDC landscape, a key distinction is made between wCBDCs and rCBDCs, which differ primarily in access and usage. An rCBDC, or general-purpose CBDC, is a digital alternative to cash that is accessible to all. It is designed to be available to the public, including households, businesses, and all other nonfinancial corporations (Shapoval, 2020). Designed for use in public transactions, it functions as the national unit of account and constitutes a direct liability of a central bank (Dionysopoulos et al., 2023). On the other hand, a wCBDC is intended for transactions between financial industry actors, such as commercial banks, nonbank financial institutions (NBFIs), financial institutions, and central banks (De Sèze, 2023; Pfister, 2024). It is a large-scale settlement asset in the interbank market (Dionysopoulos et al., 2023; Shapoval, 2020). Among the five officially launched CBDC projects, all are rCBDC projects. Beyond this distinction around the access of a CBDC, other design variables compose CBDC possibilities, varying on the technology they use. The most important and influential design aspects of a CBDC include its underlying technology, whether centralized or decentralized (Prodan et al., 2024); its provision model; its mode of operation (direct or indirect; Auer & Böhme, 2020); and its overall level of privacy. In the case of the digital euro, although the ECB is still finalizing its design, it is envisioned as an rCBDC set to be distributed through banks and private intermediaries.

On another note, the rationale behind CBDC issuance remains state and situation specific. Some benefits are more desired by certain states and explain their respective reasons for issuance. On a broad spectrum, emerging markets and developing economies see CBDCs as opportunities for financial inclusion, while advanced economies are more attracted by payment efficiency and stability (Auer et al., 2022; Maryaningsih et al., 2022). Variations in purpose result in significant design choices that influence their use and functionality, and conversely, their design can shape their purpose. For rCBDC designs similar to that of the digital euro, the motivations behind their issuance are generally rooted in strategic benefits for the state (Morales-Resendiz et al., 2021). Although some scholars remain cautious about the purported benefits of rCBDCs, citing the lack of empirical evidence regarding their long-term effects and emphasizing the need for further research on potential costs (Ozili, 2022), a growing body of literature supports their positive impact. First, an rCBDC improves payment operations by enhancing fluidity, access, security, and tracking (Auer et al., 2022; Keister & Sanches, 2021). They have the potential to strengthen monetary policies by easing the distribution of money and enhancing the transmission effect of existing monetary policy tools (Yang & Zhou, 2022). Moreover, an rCBDC can reduce illicit payments by facilitating higher controllability, data collection, reliability, and verification efficiency. This oversight helps to crack down on illegal activities such as money laundering, terrorism, and tax evasion (Shkliar, 2020; Xin & Jiang, 2023). In parallel, it can help address the decline in cash use, fostering a transition to a new non-private payment ecosystem and consolidating the role of public money (Zamora-Pérez & Nocciola, 2024).

### 2.2. Identification of Variables Driving Retail CBDC Adoption

Having laid down the general foundations to grasp retail CBDCs, a deep dive into the variables shaping their adoption is necessary. These variables have been identified across the literature through theoretical research, simulation trials, and reports on pilot-tested and fully implemented rCBDCs. The variables impacting adoption are numerous and differ widely depending on the region. The types of variables underlined in the literature constitute macro, meso, and micro levels, ranging from user perception to socioeconomic factors.

To begin with, the literature places a significant emphasis on citizens’ ability to engage with and use digital tools. Digital skills and literacy are thus a core component of adoption. The use of digital currencies presupposes a basic understanding of digital tools. Simulations show that digital skills boost rCBDC adoption, but lacking them, especially among vulnerable and older groups, constitutes a barrier (León et al., 2024; Luis, 2023). As a financial instrument, rCBDC adoption is also impacted by financial literacy (Infante et al., 2023). Consumer decisions are affected by financial knowledge (Bijlsma et al., 2023), influencing the probability of adopting an rCBDC and making low financial knowledge another obstacle to rCBDC adoption (Dionysopoulos et al., 2023). Literacy can also be viewed through the lens of CBDC awareness, as high CBDC public awareness fosters usage, an effect that grows with deeper understanding (Bijlsma et al., 2023). Awareness levels emphasize the crucial role of public communication, a foundational step toward broader adoption (Bijlsma et al., 2023; Zamora-Pérez & Nocciola, 2024). Reflecting the evolving habits of citizens, the extent of one’s country’s digital economy also drives countries to consider rCBDCs (Shapoval, 2020). While being both a product and a catalyst of financial sector evolution (Auer et al., 2022; Vives, 2019), rCBDC adoption remains directly influenced by the current level of digitalization of payment practices. Past adoption of digital solutions creates fertile ground for their acceptance (Kantar Public, 2022).

Subsequently, beyond digital ability, one’s country’s level of rCBDC adoption is also impacted by the ease with which its citizens can access and use the currency. Depending on the rCBDC, the link between user bank access and CBDC adoption varies. In countries with widespread bank access, adoption depends less on necessity and more on specific design features (Larue et al., 2020). For the digital euro, which is designed to coexist with existing banking networks, bank access becomes a supportive variable. However, this logic does not apply to a country’s overall level of financial inclusion. The enhanced accessibility rCBDCs offer to unbanked populations (Auer et al., 2022; Infante et al., 2023) suggests that a greater need for inclusion can act as a catalyst during the rCBDC rollout (Maryaningsih et al., 2022). Building on this, countries with large informal economies are more likely to pursue or pilot retail CBDCs to reduce financial exclusion and informality (Auer et al., 2022). This highlights a policy motivation, as the size of a country’s informal economy correlates with rCBDC adoption levels (Maryaningsih et al., 2022). However, the digital nature of rCBDCs also extends this need for inclusivity to digital access and connectivity. For reach and scaling, an internet connection is a prerequisite for the everyday use of rCBDCs (Prodan et al., 2024). While offline payment technology is part of the digital euro’s vision, its large-scale implementation is still under development. Moreover, the centralized design of the digital euro will demand considerable infrastructure and network requirements for stable operation (Auer & Böhme, 2020). Similarly, the inclusiveness of the digital financial ecosystem also plays a crucial role in adoption. Enhanced payment inclusivity can be a product and a precondition for rCBDC adoption. Confirming this relation, countries with significant exclusion face substantial barriers to adoption (Kantar Public, 2022; People’s Bank of China, 2021).

Another key aspect of adoption prospects is the state’s level of digital engagement. On the public level, the digitalization of public action positively influences the adoption of an rCBDC by boosting technical feasibility and public readiness. If citizens are used to digital public services, digital euro adoption will likely be smoother (Kantar Public, 2022). Digitally advanced states are also better equipped for security features necessary to meet the regulatory compliance and technical standards required for secure operations (Vives, 2019). On the private level, citizens’ relation to digital payments shapes usage, making payment method preferences play a fundamental role in shaping the adoption prospects. Declining cash is a key driver of rCBDC adoption (Náñez Alonso et al., 2021; Vives, 2019), reinforced in regions where digital payments are preferred and widespread (León et al., 2024). Ultimately, even if academic and institutional sources debate whether rCBDCs will compete with or complement cryptocurrencies, the literature links rCBDC adoption to cryptocurrency usage. While offering safer alternatives, other scholars argue that users may not clearly distinguish between the two (León et al., 2024; Prodan et al., 2024). However, what is certain is that the widespread use of digital assets creates a more favorable environment for rCBDC adoption, which positively correlates with the two asset adoption levels (Pfister, 2024; Xin & Jiang, 2023).

Finally, security, trust, and risk are critical in shaping user perception. Because the digital euro is a product of European integration, users’ inclination toward the EU will likely impact rollout. Research has shown that trust associated with the entities providing services is important for payment systems (Kantar Public, 2022). Trust in the central bank is a key factor affecting rCBDC adoption, reflecting confidence in the institution’s motives and capabilities (Bijlsma et al., 2023). Similar user perception also impacts risk assessment, as perceived risk influences uptake (León et al., 2024). rCBDCs can be perceived as a safe asset during times of financial instability because they are a central bank’s direct liability, making them a safer option than commercial bank money, which carries the credit risk of its issuing institution (People’s Bank of China, 2021). In periods of stress, perceptions may drive users to adopt and convert deposits into rCBDC rapidly. Though private intermediaries will distribute the digital euro under a two-tier model, it remains issued and guaranteed by the ECB, unlike commercial bank money, which is a private liability. However, the digital euro’s stability also depends on its infrastructure’s security. Its digital nature makes it prone to cybersecurity threats. Stress on the infrastructure of rCBDC systems can compromise functionality and user confidence, making robust design features and protective measures indispensable (People’s Bank of China, 2021).[^1] Thus, a country’s capacity to ensure cybersecurity protection, which differs from general digital security by the depth and sophistication of its mechanisms, is a key variable impacting both implementation feasibility and adoption readiness (Shapoval, 2020). Closely linked to a state’s cybersecurity capacity, surveys show that concerns about digital privacy and security rank among the top issues for European citizens regarding digital infrastructures. There is a blurred line between security and privacy, as a cybersecurity breach can easily become a privacy violation. However, despite their link, research suggests an inverse relationship between the two on rCBDC adoption. This tension is evident in CBDC design choices, where privacy and security features often involve trade-offs. Regarding security, studies show that the more people prioritize it, the more likely they are to adopt an rCBDC (Bijlsma et al., 2023). Trust in public institutions, such as central banks, is higher than in private issuers to solve fraud, data breaches, and loss of funds (Auer et al., 2022). Conversely, privacy concerns are shown to influence intentions negatively. Several studies highlight that a lack of payment privacy can reduce consumer intention to use rCBDCs (Barresi, 2023; Dionysopoulos et al., 2023; Kantar Public, 2022). Public distrust in the banking system also contributes to heightened concerns around privacy and surveillance. While EU regulations set a privacy baseline, national implementation shapes variations in user concerns. Despite EU efforts to enhance privacy, the ECB has confirmed that cash-like anonymity would not be part of the initial rollout, ultimately impacting adoption.

### 2.3. Research Gap: Adoption Readiness Measurement for the Digital Euro

Though very recent, the existing literature provides a solid basis to understand the design, motivations, and function of rCBDCs. It provides an in-depth account of how and why adoption can succeed while acknowledging existing gray areas and unverified correlations that require further investigation.

However, when it comes to adoption, from the sources available, no specific theoretical model has been developed to enable the measurement of adoption readiness. Although simulations and pilot testing frameworks exist, no adjustable and theoretical model, such as a composite index, has yet emerged. The field of prospective adoption research thus remains underexplored in the context of rCBDC research. This is particularly true in the specific case of the digital euro. On this rCBDC, the scientific literature remains scarce. Given the inability to empirically test adoption levels prior to EU legal adoption, combined with the socioeconomic asymmetries across the Eurozone that may profoundly influence adoption readiness levels, there is a clear need for further research.

This paper develops a model specifically tailored to the Eurozone context and assesses the impact of key adoption variables to measure the prospective adoption readiness of the digital euro. Tackling insufficiencies in rCBDC research, it aims to identify and compare asymmetries across member states, with the aim of predicting where and why adoption will likely flourish or fail.

## 3. Theoretical Framework

The above-listed variables encapsulate both individual-level behavioral and structural-environmental factors. The theoretical background behind rCBDC adoption integrates diverse theoretical rationales, making the index integrate elements from technology acceptance models (Davis, 1989), institutional and economic readiness frameworks (IMD, 2024; OECD, 2024), and innovation diffusion theory (Rogers, 1962). This diverse background allows us to account for all the factors likely to influence digital euro rollout.

However, these theories only model the variable selection process. The rest of the paper uses established index methodologies as practical guides, applying them to a new robust model (Economist Intelligence Unit, 2023; Institute for Economics & Peace, 2024; OECD, 2024; United Nations Development Programme, 2024). The OECD further supports these foundations through its *Handbook on Constructing Composite Indicators* (OECD & European Commission Joint Research Centre, 2008).

## 4. Methodology

### 4.1. Research Design

#### 4.1.1. Variable Selection Process

The identification and selection of the variables that evaluate the levels of adoption readiness for the digital euro are grounded in the previous literature review on rCBDC adoption. The variables chosen are derived from theoretical and empirical frameworks, notably rCBDC pilot testing worldwide. It is important to note that the above-presented variables do not compose the entirety of factors impacting adoption. However, in the context of the parameters of this research, they are the most relevant. Further design and operational factors, adoption incentives, and implementation deeply impact rCBDC adoption. Yet, measuring these variables is either irrelevant to the problem presented or impractical given the digital euro’s still-evolving nature. Design features illustrate this point well. The digital euro will have a single design across countries, making it irrelevant for cross-country comparisons. Since the design is still evolving, relying on speculation would undermine the research’s scientific validity.

After this prior selection, a multistep process is established to ensure a rigorous linking process. Emphasis is placed on each variable’s demonstrated importance based on its relevance and recurrence within the literature. Each variable is linked to at least one source that justifies its inclusion in the selection. Moreover, the variables must be empirically verifiable through their linkage to relevant indicators and empirical data. The selected variables are subsequently organized into broader dimensions, representing thematic clusters of adoption-related factors. These dimensions have a role and function, as they do not simply group variables but impact aggregation methods. In the results, each dimension score reflects the combined contribution of the variables it encompasses, thereby regrouping different numbers of related and potentially correlated variables into one-dimensional scores.

Following these guidelines, a total of 17 variables were selected and grouped into the following four dimensions.[^2] Figure 1 illustrates the abovementioned variables, categorizing them within their respective dimensions.

**Figure 1**  
*Dimensions and Variables of the Digital Euro Comparative Adoption Readiness Index*

![Figure 1: Dimensions and Variables of the Digital Euro Comparative Adoption Readiness Index](figures/figure-01.png)

The first dimension (D1) measures member states’ ability to engage with and effectively use digital tools. Under the label “Digital Readiness and Capabilities,” it is composed of four indicators, namely digital skills and literacy (Bijlsma et al., 2023; León et al., 2024; Luis, 2023), financial literacy (Bijlsma et al., 2023; Dionysopoulos et al., 2023; Infante et al., 2023), CBDC awareness (Bijlsma et al., 2023; Zamora-Pérez & Nocciola, 2024), and the overall digitalization of the economy (Auer et al., 2022; Kantar Public, 2022; Shapoval, 2020; Vives, 2019). These indicators assess each member state’s citizens’ capacity to understand and confidently use the digital euro.

The second dimension (D2) evaluates member states’ citizens’ potential to access the digital euro. Labeled “Access and Infrastructure,” it includes five key indicators: user bank access (Larue et al., 2020), financial inclusion depth (Auer et al., 2022; Infante et al., 2023; Maryaningsih et al., 2022), digital infrastructure and connectivity (Auer & Böhme, 2020; Prodan et al., 2024), inclusivity of the digital financial ecosystem (Kantar Public, 2022; People’s Bank of China, 2021), and the size of the informal economy (Auer et al., 2022; Maryaningsih et al., 2022). These factors collectively reflect both physical and financial access to digital payment systems, as well as the structural readiness of each Eurozone member to support widespread rCBDC adoption.

The third dimension (D3) captures how member state populations interact with digital services and payment methods. The dimension “Digital Behavior and Preferences” comprises three indicators: the level of digital public services (Kantar Public, 2022; Vives, 2019), payment method preferences (Kantar Public, 2022; León et al., 2024; Náñez Alonso et al., 2021; Vives, 2019), and cryptocurrency usage (León et al., 2024; Pfister, 2024; Prodan et al., 2024; Xin & Jiang, 2023). These indicators provide insights into citizens’ overall behavioral alignment with the use of a retail CBDC through openness and familiarity with digital payments.

The fourth and final dimension (D4), titled “Security and Trust,” measures safety and trust on a wide scale, from user perception to the level of national digital protection. It includes five indicators: trust in EU institutions (Bijlsma et al., 2023; Kantar Public, 2022), exposure to banking risk (León et al., 2024; People’s Bank of China, 2021), the overall capacity for digital and cybersecurity protection (People’s Bank of China, 2021; Shapoval, 2020), user security concerns (Auer et al., 2022; Bijlsma et al., 2023), and user privacy concerns (Barresi, 2023; Dionysopoulos et al., 2023; Kantar Public, 2022). This dimension is critical in understanding user confidence, a core determinant in whether populations will adopt the digital euro.

#### 4.1.2. Indicator Operationalization and Linkage

The variables are then operationalized to ensure empirical measurement, linking each one to a specific indicator. The identification process revealed concept- and perception-based variables underlying the complexity of adoption dynamics. Considering the different types of variables identified, both types cannot be captured using the same measurement approach. For concept-based variables (e.g., financial inclusion), the scientific literature is reviewed, and the most robust and widely recognized measurement method is selected. The operationalization of perception-based variables uses survey responses or directly linked statistical data (e.g., user privacy concerns). Although asymmetrical, this procedure maintains the fit-for-purpose principle, allowing for the identification of the most appropriate measurement method for each variable.

### 4.2. Data Sources

#### 4.2.1. Data Selection, Verification, and Quality Procedure

The last step of the operationalization process is the dataset collection phase. The index relies on external datasets, as the study does not involve creating or collecting new data. Data sourcing follows a hierarchical structure, prioritizing EU institutional data over datasets derived from academic or international organizations. This source prioritization is established due to the consistency of EU datasets, which apply harmonized standards across member states, ensuring that datasets are fully comparable. For contextual relevance and to avoid distortions from the COVID-19 period, only data from January 2021 to March 2025 are selected. The data used include composite indices, indicator scores, survey-based data, and macroeconomic or political datasets without imposing strict limitations. Within those, priority is given to composite indices, which aggregate multiple indicators linked to one specific variable, strengthening the reliability of the final score.

Each chosen dataset undergoes criteria verification to ensure data quality and reliability. This verification is grounded in criteria based on the EU’s *Data Quality Guidelines* (Publications Office of the European Union, 2021) in addition to tailored criteria for the specific context of this study (e.g., temporal relevance). These criteria are designed to assess multiple data quality dimensions, namely source authority and transparency, methodological rigor, temporal and geographical relevance, ethical and reproducibility standards, and construct validity.[^3] The evaluation relies on information collection and analysis, drawing on each dataset’s methodological notes and documentation to establish quality ratings. Due to practical limitations, the assessment is based solely on the authors’ declarations and does not include a direct examination of the raw data or the full methodological protocols. This process runs a necessary refinement phase where significant noncompliance of datasets excludes them from the selection, with replacements made to ensure consistency with the study’s scope.[^4]

Regarding missing data, any dataset containing more than three missing values across Eurozone countries is excluded from the analysis. Datasets with fewer missing values than that threshold see their respective missing data replaced by a Eurozone average founded on the available data points. As complete datasets referencing all Eurozone countries remain scarce, data availability limitations would have limited the number of variables measured, ultimately limiting the index goal. This procedure aims to preserve the results’ comparability and credibility while avoiding introducing artificial trends, prioritizing data integrity over completion.

#### 4.2.2. Final Dataset Overview

As a result of applying the guidelines mentioned above, and notably the criteria verification phase, datasets and indicators were substituted or excluded. The final selection of datasets used for the index is presented in Table 1, alongside the corresponding variable–indicator pairs.

**Table 1**  
*Operationalization of the Variables and Data Linkage*

| Variable | Indicator | Dataset / source | Data type |
|:--|:--|:--|:--|
| Digital skills and literacy (V1) | Individuals with basic or above-basic overall digital skills | Figure 11 – DESI 2022 (European Commission, 2022a) | Percentage (survey-based) / numerical datasets |
| Financial literacy (V2) | Overall financial literacy scores | P55 – Eurobarometer 525 (European Commission, 2023a) | Composite index score / categorical and ordinal datasets |
| CBDC awareness (V3) | Awareness of discussions on the possible introduction of a digital euro | Q8 – Eurobarometer 509 (European Commission, 2022b) | Survey answer / numerical datasets |
| Digitalization of the economy (V4) | Integration of digital technology score | Figure 43 – DESI 2022 (European Commission, 2022a) | Composite score |
| User bank access (V5) | Number of bank offices per 100,000 adults | SSI (European Central Bank, 2023) | Quantitative / numerical datasets |
| Financial inclusion depth (V6) | Account ownership (% of population aged 15+) | Table B.1 – Findex 2021 (Demirgüç-Kunt et al., 2022) | Percentage (survey-based) / numerical datasets |
| Size of the informal economy (V7) | Informal economy as % of GDP (MIMIC model) | Appendix E – CESifo (Asllani et al., 2022) | Modeled estimate / numerical datasets |
| Digital infrastructure and connectivity (V8) | Broadband connectivity score | Figure 14 – DESI 2022 (European Commission, 2022a) | Composite score / numerical datasets |
| Inclusivity of the digital financial ecosystem (V9) | Digital Financial Ecosystem Inclusivity Index | Figure 15 (Theal & Dvorak, 2024) | Composite index score / numerical datasets |
| Level of digital public services (V10) | Digital public services score | Figure 66 – DESI 2022 (European Commission, 2022a) | Composite score / numerical datasets |
| Payment method preferences (V11) | Preferred payment instrument (cash, card, digital, etc.) | Chart 19 – SPACE 2022 (European Central Bank, 2022) | Survey answer / numerical datasets |
| Cryptocurrency usage (V12) | Current or past ownership of cryptocurrencies | Q3 – Eurobarometer 509 (European Commission, 2022b) | Survey answer / numerical datasets |
| Trust in EU institutions (V13) | Votes for Eurosceptic parties | Figure 3 – WP 03/2023 (Rodríguez-Pose et al., 2023) | Electoral data / numerical datasets |
| Exposure to banking risk (V14) | Liquidity coverage ratio of banks | SUP (European Central Bank, 2025) | Composite risk score / numerical datasets |
| Cybersecurity protection (V15) | Cybersecurity and digital infrastructure protection score | p. 38 – GCI 2024 (International Telecommunication Union, 2024) | Index score / categorical and ordinal datasets / numerical datasets |
| User security concerns (V16) | Concerns about digital tools and internet use | QB3 – Eurobarometer 518 (European Commission, 2021) | Survey answer / numerical datasets |
| User privacy concerns (V17) | Concerns about privacy in the digital society | QB3 – Eurobarometer 518 (European Commission, 2021) | Survey answer / numerical datasets |

### 4.3. Statistical Analysis Technique

#### 4.3.1. Data Normalization Methodology

Turning to the calculation, the index’s scoring system uses the standard min–max rescaling method, normalized to a 1–100 scale. This approach is the most suitable for measuring relative readiness among Eurozone countries by capturing relative differences between countries and not a universal benchmark. This normalization is calculated according to the following:

$$
\text{Min–Max Rescaling}\ (1\text{–}100) = \left(\frac{X - \mathit{Min}}{\mathit{Max} - \mathit{Min}}\right) \times 99 + 1 \tag{1}
$$

For normalization, different data treatment procedures are exercised depending on dataset types. Among the diverse types of datasets used, the datasets are categorized into two narrowly defined types, based on the structure of the data they generate: numerical and categorical datasets. This distinction aims to produce two specific normalization procedures to ensure that all indicators are expressed on a comparable scale.[^5]

For numerical datasets, normalization is exercised to a common 1–100 scale. This normalization preserves the relative distance between countries in the measurement and ensures that each metric contributes comparably to the index. Because this approach is sensitive to significant outliers, possibly producing data compression, the raw datasets are reviewed to ensure no capping is necessary.[^6] A two-step process is applied to categorical and ordinal datasets (e.g., overall financial literacy scores). First, all scores are converted into ordinal scores (e.g., 1 to 5 scale), and then a weighted average score is calculated based on the distribution within each category. This score is then normalized to a 1–100 scale using the same min–max rescaling formula.[^7]

The procedure for handling negatively correlated variables is a data inversion process. This means that for indicators where higher values negatively impact adoption, the scoring is reversed to ensure that a higher score always denotes a more favorable environment for adoption. When data come from bar charts rather than raw datasets, a standardized data extraction process is implemented to ensure accuracy using specialized software.[^8]

#### 4.3.2. Weighting Scheme

After converting the datasets into comparable scales, calculating a final score implies combining the datasets to produce both dimensional and multidimensional scores.[^9] In that process, the weighting scheme significantly impacts these scores. The sub-index (i.e., dimension level) and final index (i.e., multidimensional level) will be calculated on an equal weighting scheme. For all variable–indicator couples, equal weights will be assigned to calculate the sub-index score. This sub-index score is calculated according to:

$$
\text{Score}(D_i) = \frac{1}{n_i}\left(x_{i1} + x_{i2} + \dots + x_{in_i}\right) \tag{2}
$$

This weighting scheme is also applied to dimensions, meaning that regardless of the number of indicators in a dimension, they contribute equally to the final index score of each member state. The final index score of each Eurozone member is calculated according to:

$$
\text{Final Index Score} = \frac{1}{m}\left[\text{Score}(D_1) + \text{Score}(D_2) + \dots + \text{Score}(D_m)\right] \tag{3}
$$

Thus, for example, “Digital Readiness and Capabilities” (D1), which is composed of four variables, and “Access and Infrastructure” (D2), which includes five variables, will carry equal weight in the index. This ensures that each dimension contributes equally to the final score regardless of the number of indicators it contains, preventing any single dimension from dominating the overall result due to a higher number of sub-indicators. This represents a significant detail because these dimensions represent equally important fields of adoption, with sub-indicators largely correlated. Within the index-building literature, the use of equal weights is a common approach when there is no consensus on which variable for the object of measurement at hand. This avoids injecting subjective biases and normative judgments into the results. Given the novel nature of rCBDC research and the lack of scientifically rigorous backing on the impact of adoption variables, this weighting scheme allows for methodological neutrality.

#### 4.3.3. Aggregation Method

The final step in constructing the index is aggregating the dimension scores into a final index score for each Eurozone member. While the weighting shows how much each dimension matters, aggregation shows how those dimensions are combined, dependent on the kind of relationship we assume between them.

An arithmetic mean aggregation based on linear averaging will be performed for this index. Because equal weighting is applied, this arithmetic mean aggregation effectively gives an average of the scores of each dimension. In line with the previously adopted equal weighting scheme, linear averaging emerges as the most appropriate aggregation. As the primary purpose of this index is to highlight where countries stand and how they compare, rather than disqualifying outliers, linear averaging is the more neutral choice. In the context of rCBDC prospective adoption measurement, over-penalizing imbalances lacks strong scientific justification, as these asymmetries can often be addressed through policy responses. Therefore, weaknesses in one dimension may be offset by strengths in another, allowing a successful rollout of the rCBDC. However, this assumption will be critically examined.

#### 4.3.4. Sensitivity Analysis Design

Because of the limitations of equal weighting and linear averaging, a sensitivity analysis is conducted to test the results’ robustness. This verification phase aims at demonstrating that the methodological choices do not overly influence the index’s final scores. This sensitivity analysis will be twofold, each part proof-testing different aspects of the index’s method.

First, as mentioned previously, a test is conducted on the assumption that all dimensions are compensatory. An alternative index score calculation is operated to test the sensitivity of the composite index results to different aggregation logics. This alternative aggregation is a geometric mean method, which uses distribution-sensitive composite indices (United Nations Development Programme, 2022). The geometric mean aggregation method is calculated according to:

$$
\text{Index Score}_{GM} = \left[\text{Score}(D_1) \times \text{Score}(D_2) \times \dots \times \text{Score}(D_m)\right]^{1/m} \tag{4}
$$

While the arithmetic mean reflects a compensatory approach, in contrast, the geometric mean penalizes imbalance, as it multiplies dimension scores rather than adding them. Geometric means highlight the negative impact of significant weaknesses in one dimension, supporting the idea that, regardless of strengths in other areas, the absence of this dimension can significantly hinder overall adoption.

Then, a robustness check is conducted on the weighting scheme by operating a Monte Carlo simulation while applying base arithmetic mean aggregation.[^10] A Monte Carlo simulation operates the index calculation a thousand times, varying the base weights randomly within realistic ranges each time (±20%). This simulation is key to assessing the robustness of the equal weight scheme by exploring the full range of possible outcomes. If results are stable across variations, then the index score results are robust and viable.

Beyond this internal robustness checking, the index’s transparency intends to enable external and independent validation. The appendices comprise all the datasets used in their raw and normalized forms, alongside each Eurozone member’s sub-index dimensional scores and final index score.

## 5. Results

### 5.1. Overall Index Results: Score Distribution and Comparative Assessment

Given the index’s comparative nature, the scores do not reflect absolute values but rather represent relative differences in digital euro adoption readiness among Eurozone members. Each score is a composite indicator, where higher values signify comparatively greater preparedness relative to neighbors. These are not absolute percentages, but standardized scores based on inner Eurozone variation. Table 2 presents the results for digital euro adoption readiness, ranging from the highest to the lowest scores in table format, while Figure 2 presents those results as a bar chart.

**Table 2**  
*Digital Euro Adoption Readiness Index Scores*

| Country | ISO code | Adoption readiness score | Rank |
|:--|:-:|:-:|:-:|
| Luxembourg | LU | 63.22 | 1 |
| Netherlands | NL | 61.13 | 2 |
| Finland | FI | 58.87 | 3 |
| Spain | ES | 56.43 | 4 |
| Slovenia | SI | 55.25 | 5 |
| Ireland | IE | 54.89 | 6 |
| Slovakia | SK | 53.36 | 7 |
| Lithuania | LT | 52.26 | 8 |
| Germany | DE | 50.92 | 9 |
| Cyprus | CY | 50.24 | 10 |
| Portugal | PT | 50.11 | 11 |
| Estonia | EE | 49.38 | 12 |
| Austria | AT | 49.25 | 13 |
| Italy | IT | 48.28 | 14 |
| Malta | MT | 45.69 | 15 |
| Croatia | HR | 44.76 | 16 |
| Latvia | LV | 44.62 | 17 |
| France | FR | 43.76 | 18 |
| Belgium | BE | 43.21 | 19 |
| Greece | EL | 36.99 | 20 |

**Figure 2**  
*Digital Euro Adoption Readiness Index Scores (Bar Chart)*

![Figure 2: Digital Euro Adoption Readiness Index Scores (Bar Chart)](figures/figure-02.png)

Overall, the results reveal considerable variation in readiness across the 20 Eurozone members, with values ranging from 36.99 (Greece, EL) to 63.22 (Luxembourg, LU). However, while a 26-point gap exists between the most and least prepared states, the overall range is within a moderate band, suggesting no country is drastically unprepared relative to peers. The Eurozone average is 50.63, while the median score is 50.17. These two close scores suggest that adoption readiness is relatively balanced with no strong skew. The median between 11th-place Portugal (PT – 50.11) and 10th-place Cyprus (CY – 50.24) indicates a rounded distribution across the Eurozone. Most countries fall between 45 and 55, concentrating around the median, indicating a central bloc of countries that exhibit relatively similar levels of preparedness. This further reaffirms that distribution among Eurozone members is relatively balanced, concentrated around moderate comparable adoption scores.

However, distinct groups of top performers and underperformers emerge in contrast to this central bloc. In terms of overall adoption scores, Luxembourg (LU – 63.21) ranks as the top performer, closely followed by the Netherlands (NL – 61.13), Finland (FI – 58.87), Spain (ES – 56.43), and Slovenia (SI – 55.25). These countries can be considered adoption leaders, each achieving a score above the 55-point threshold. In contrast, the lowest scores are observed in Greece (EL – 36.99), followed by Belgium (BE – 43.21), France (FR – 43.76), Latvia (LV – 44.62), and Croatia (HR – 44.75). These five lowest performers are considered the least prepared for digital euro adoption, all ranking below the 45-point threshold. The average score among the top five performers is 58.58, compared to 42.27 for the bottom five, illustrating a substantial readiness gap between leaders and laggards.

From the results of the Digital Euro Comparative Adoption Readiness Index, a clear tiered pattern emerges, suggesting five distinct profiles of digital euro readiness. These are informal tiers of adoption readiness across the Eurozone, highlighting relative difference. Eurozone countries are grouped into five categories: high readiness (≥ 55), above-average readiness (50–< 55), below-average readiness (45–< 50), low readiness (40–< 45), and minimal readiness (< 40). These categories are distributed fairly, with one notable outlier identified. Figure 3 illustrates this classification of digital euro readiness across member states.

**Figure 3**  
*Classification of Eurozone Members by Level of Digital Euro Adoption Readiness*

![Figure 3: Classification of Eurozone Members by Level of Digital Euro Adoption Readiness](figures/figure-03.png)

Within this classification, the high readiness category (≥ 55) stands out, comprising countries leading in digital euro adoption, significantly outperforming the Eurozone average and demonstrating a strong comparative advantage in preparedness. The above-average readiness category (50–< 55) forms a competitive group positioned just above the central trend, with moderately higher readiness levels than the Eurozone mean and median. Next comes the below-average category (45–< 50), which occupies a broad middle ground and illustrates a relative convergence among many Eurozone members, their proximity to the average highlighting a shared baseline of adoption readiness. Further down, the low readiness category (40–< 45) includes members falling beneath the main distribution band, signaling specific comparative challenges in digital adoption that set them apart from the Eurozone core. Finally, the minimal readiness category (< 40) points to significant structural barriers to digital euro adoption relative to their Eurozone peers. This tiered structure highlights that while general convergence around comparable readiness levels exists, comparative differences persist at both ends of the spectrum.

However, one clear outlier can be underlined, not only recording the lowest score but belonging to a different order of magnitude in terms of readiness: Greece. Greece is comparatively isolated, which indicates the unique situation it could face in the rollout. Indeed, compared to top performers who exceed the average by comparable gaps, the difference between the best performers, Luxembourg and the Netherlands (≈ 2 points), is much smaller than the gap between Belgium and Greece (≈ 6 points). While Luxembourg ranks first with the highest adoption readiness score, its relative distance from the next-highest countries remains moderate. It thus forms part of the broader high-readiness group rather than constituting an extreme outlier. In contrast, Greece’s significant underperformance constitutes a distinct category. These differences suggest that although many countries are similarly positioned, differentiated strategies may be necessary for certain member states to address their specific needs.

This visual distribution suggests that the digital euro adoption prospect does not mirror traditional informal groupings within the EU between southern, northern, and eastern member states. Indeed, one might have hypothesized that the informal categories among Eurozone countries would establish a clear division in rCBDC adoption prospects. However, the results clearly show that no such categorical distribution exists. The members of these informal categories span along all the distribution with no clear geographical and economic groupings. For instance, countries with a large gross domestic product (GDP) cover the spectrum, with France (FR) and Italy (IT – 48.28) ranking in the bottom half despite being within the top three largest economies in the Eurozone (World Bank Group, 2025). These rankings show that a strong economy is not a clear driver for rCBDC adoption. Continuing this economic analysis, Slovenia (SI – 55.25) punches significantly above its economic weight, ranking fifth overall and joining the top category despite being the 14th smallest Eurozone economy. Other Eurozone members, such as Luxembourg, significantly outperform their GDP. However, considering these observations, the relationship between GDP, GDP per capita,[^11] and digital euro adoption readiness is further investigated by testing their correlations (Eurostat, 2025a, 2025b). Figures 4 and 5 present their correlation through scatter graphs.[^12]

**Figure 4**  
*Correlation Between Total GDP and Digital Euro Adoption Readiness Scores (2024)*

![Figure 4: Correlation Between Total GDP and Digital Euro Adoption Readiness Scores (2024)](figures/figure-04.png)

**Figure 5**  
*Correlation Between GDP per Capita and Digital Euro Adoption Readiness Scores (2024)*

![Figure 5: Correlation Between GDP per Capita and Digital Euro Adoption Readiness Scores (2024)](figures/figure-05.png)

The two economic indicators do not display the same relationship with adoption readiness. While total GDP shows a very weak negative correlation, which is not statistically significant (*p* = .862), GDP per capita, on the other hand, exhibits a moderate positive correlation that is statistically significant (*p* = .014). Thus, GDP per capita, with a correlation coefficient of approximately .542, can be considered a variable impacting adoption.

### 5.2. Sub-Index Analysis: Strengths and Weaknesses Across the Eurozone

The unique distribution that digital euro prospective adoption readiness follows is partly due to the nature of the variables and dimensions it mobilizes. Even if some countries obtain stable results across dimensions (i.e., sub-indices), for the most part, this distribution is heterogeneous, and even more so when it comes to their specific indicators. Because adoption drivers are numerous and largely uncorrelated, it is rare for a country to dominate all dimensions of readiness; even top performers have room for improvement in certain dimensions. The Eurozone averages of this sub-index distribution of digital euro adoption readiness are presented in Figure 6.[^13]

**Figure 6**  
*Sub-Index Eurozone Averages for Digital Euro Adoption Readiness (Bar Chart)*

![Figure 6: Sub-Index Eurozone Averages for Digital Euro Adoption Readiness (Bar Chart)](figures/figure-06.png)

There lies a notable gap between the above-average scores of two dimensions, Digital Behavior and Preferences (D3) and Security and Trust (D4), which primarily capture perceptions and behavioral patterns. In contrast, the two opposing dimensions, Digital Readiness and Capabilities (D1) and Access and Infrastructure (D2), which are based mainly on empirical indicators, such as digital skills and infrastructure measurements, score below the average. This gap reveals a noteworthy difference between the willingness to adopt the digital euro and the means put in place for that adoption, the latter being comparatively weaker. This signifies discrepancies between user expectations and available resources. This distribution varies for each Eurozone member. The following sections delve deeper into each of the four dimensions of readiness, analyzing their distribution across Eurozone members to unpack the drivers behind the index’s overall rankings. This process is valuable to understand country profiles and identify the specific strengths and weaknesses across Eurozone members compared to their counterparts.[^14]

#### 5.2.1. Dimension D1: Digital Readiness and Capabilities

The dimension Digital Readiness and Capabilities (D1) assesses member states’ ability to engage with and effectively use digital tools. Figure 7 presents the aggregated results for this dimension, which comes out with an average of 45.95.

**Figure 7**  
*Digital Readiness and Capabilities (D1) Scores (Bar Chart)*

![Figure 7: Digital Readiness and Capabilities (D1) Scores (Bar Chart)](figures/figure-07.png)

The dimension is topped by the Netherlands (NL – 70.9), explained by consistent scores across economic digitalization levels, skills, and literacy. At the bottom, Latvia (LV – 14.1) is in a critical situation. These scores shape the largest gap between the highest and lowest performers across all dimensions (56.2 points). Within the highest performers, Austria (AT – 59.8) and Malta (MT – 58.5) outperform their final index score through consistent scores across all the dimension indicators, outlining these members’ comparative advantage. Among the lowest performers, no outlier is identified. However, France (FR – 26.8) and Latvia show relative weaknesses, particularly impacting their final index score rating, weaknesses that underline significant room for improvement in these two countries, particularly as their score is not shaped by the negative impact of one specific variable but rather by underperformance in numerous digitalization variables.

Across all the indicators used within this dimension, digital skills and literacy (V1 – 37.77) has the lowest average, while surprisingly, CBDC awareness (V3 – 55.05) obtains the highest average score. This shows that many countries are aware of central bank digital currencies but that there remains a need to improve foundational digital competencies.

#### 5.2.2. Dimension D2: Access and Infrastructure

The dimension Access and Infrastructure (D2) evaluates member states’ citizens’ potential to access the digital euro. Among the four, this dimension has the lowest average (D2 – 39.23), highlighting substantial room for improvement compared to the others. Figure 8 presents the aggregated results for this dimension.

**Figure 8**  
*Access and Infrastructure (D2) Scores (Bar Chart)*

![Figure 8: Access and Infrastructure (D2) Scores (Bar Chart)](figures/figure-08.png)

This dimension stands apart due to its unique distribution, as it does not reflect the results of the final index score. With its top five highest performers being Spain (ES – 62.7), Italy (IT – 59.4), Lithuania (LT – 53.9), France (FR – 53.2), and Germany (DE – 52.9), significant shifts can be outlined in this distribution from the mean index. The prominent economies of the EU score higher in this dimension due to these countries’ strong performance on the user bank access indicator (V5 – 16.55). These scores reflect their tradition of maintaining a widespread network of bank branches, significantly outperforming the Eurozone average on this indicator. On the opposite side of the spectrum, the lowest score is Croatia (HR – 12.34). Among the bottom five, the distribution does not shift as much, but a significant outlier remains: Finland (FI – 28.2). The country drops to 17th place, particularly due to high scores in negatively correlated indicators (V6 and V9). Besides Finland, the lowest score is Croatia (12.34), with a gap of 40 points from the Eurozone’s best score. This gap displays asymmetry but also a more global need for improvement on a Eurozone-wide scale.

As with Finland, this dimension generally underlines the dual effect of the negatively correlated variables financial inclusion depth (V6 – 36.02) and size of informal economy (V9 – 27.00). As most European countries have formalized economies and high financial inclusion, the sub-index average is skewed down, indicating that the EU lacks the possibility of financial integration through its rCBDC rollout.

#### 5.2.3. Dimension D3: Digital Behavior and Preferences

Digital Behavior and Preferences (D3) captures how member state populations interact with digital services and payment methods. It comprises three indicators and represents the smallest dimension, with an average score of 50.8, as illustrated in Figure 9.

**Figure 9**  
*Digital Behavior and Preferences (D3) Scores (Bar Chart)*

![Figure 9: Digital Behavior and Preferences (D3) Scores (Bar Chart)](figures/figure-09.png)

Luxembourg (LU – 75.1) tops this dimension, while Germany (DE – 22.4) sits at the bottom. Within the top five, Finland (FI – 74.9) and the Netherlands (NL – 74.8) combine high scores across all the sub-indicators, highlighting their significant competitive advantage driven by citizens exhibiting behaviors and preferences highly conducive to rCBDC adoption. At the bottom, Germany significantly underperforms, dropping from its ninth place in its mean score to the bottom within that category. Surprisingly, despite having good digital public services scores, large economies such as Germany, France (FR – 38.6), and Italy (IT – 31.2) underperform primarily due to the payment habits of their citizens. They show low crypto adoption and an inclination toward traditional payment preferences.

Among the outliers, Estonia (EE – 67.2) outperforms its final score, climbing from 12th to fourth within this dimension. This strong score outlines a deeper trend: northwestern Eurozone members achieve high scores in this dimension, driven by their tech-savvy populations and well-developed public digital infrastructures.

#### 5.2.4. Dimension D4: Security and Trust

The final dimension, Security and Trust (D4), measures safety and trust on a broad scale, from user perception to the level of national digital protection. Figure 10 presents the aggregated results for this dimension, obtaining the largest average of 66.54.

**Figure 10**  
*Security and Trust (D4) Scores (Bar Chart)*

![Figure 10: Security and Trust (D4) Scores (Bar Chart)](figures/figure-10.png)

Luxembourg (LU – 88.2) leads this dimension, achieving the highest sub-index score from the four dimensions through homogeneous strong sub-indicators. At the opposite end of the spectrum, Malta (MT – 43.9) ranks lowest in the distribution. Through the variables it mobilizes, this dimension draws on the comparative advantage of Eurozone members, as reflected in the scores obtained in security, trust, and riskiness indicators that foster rCBDC adoption. This category’s upward bias signifies overall EU readiness in this dimension compared to others, while a significant gap of 44.4 points between the top and bottom still exists. However, a significant range is visible toward the middle, with five countries sitting between scores of 69 and 67. This depicts a relative clustering around the Eurozone average despite broader disparities at the extremes.

One important aspect of this dimension is the combined effect of security and privacy concerns. These two indicators are inversely correlated with adoption, and a particular distribution of concerns creates the ideal balance for smooth adoption: low privacy concerns combined with high security concerns. Germany (DE – 83.8) and Slovakia (SK – 75.7) have this type of distribution, explaining why they largely outperform their mean scores to enter this dimension’s top five. Likewise, Latvia (LV – 62.0) has the best compatibility scale for that distribution, with its security concern being the highest (V16 – 100.0) and privacy concerns the lowest (V17 – 100.0), notably fueled by a significant lack of cybersecurity protection (V15 – 1.0). On the opposite end of the spectrum, Greece (EL – 56.1) has the opposite distribution, stressing privacy (V17 – 1.0) over security concerns (V16 – 21.8). However, the main outlier of this dimension is the Netherlands, which, despite finishing second place in the mean score, drops to 16th place within this sub-index, a result explained by very high privacy concerns.

Furthermore, as Euroscepticism has been rising, some countries see their dimensional sub-index score dampened by their level of EU trust. Among the bottom five, France (FR – 56.5) and Italy (IT – 57.9) show strong cyberinfrastructure combined with low European institutional trust, which hurts the final score in this dimension.

### 5.3. Sensitivity Analysis and Robustness Assessment

As previously outlined in the methodology, the index undergoes further scrutiny through a sensitivity analysis that alters its construction parameters. This procedure enables the assessment of the methodology’s strength by examining how design variations affect its results.

The first step of the sensitivity analysis consists of changing the aggregation method to a geometric mean aggregation, penalizing imbalance through multiplication. This aggregation method supports a noncompensatory view of rCBDC dimensions to strengthen the impact of significant weaknesses in one dimension. Table 3 presents the results of the geometric mean aggregation alongside rankings, compared with the scores of the index’s mean aggregation (arithmetic aggregation). Figure 11 puts these results in bar chart format.

**Table 3**  
*Digital Euro Prospective Adoption Final Index Score: Arithmetic vs. Geometric Mean Aggregation*

| Country | ISO code | Rank (arithmetic mean) | Arithmetic mean final index score | Rank (geometric mean) | Geometric mean final index score | Movement |
|:--|:-:|:-:|:-:|:-:|:-:|:-:|
| Luxembourg | LU | 1 | 63.21 | 1 | 62.62 | 0 |
| Netherlands | NL | 2 | 61.13 | 2 | 60.33 | 0 |
| Finland | FI | 3 | 58.87 | 3 | 57.88 | 0 |
| Spain | ES | 4 | 56.43 | 4 | 56.14 | 0 |
| Slovenia | SI | 5 | 55.25 | 5 | 54.55 | 0 |
| Ireland | IE | 6 | 54.89 | 6 | 53.28 | 0 |
| Slovakia | SK | 7 | 53.36 | 7 | 52.26 | 0 |
| Lithuania | LT | 8 | 52.26 | 8 | 51.56 | 0 |
| Germany | DE | 9 | 50.92 | 9 | 50.92 | 0 |
| Cyprus | CY | 10 | 50.24 | 10 | 50.24 | 0 |
| Portugal | PT | 11 | 50.11 | 11 | 49.74 | 0 |
| Estonia | EE | 12 | 49.38 | 12 | 48.94 | 0 |
| Austria | AT | 13 | 49.25 | 13 | 48.23 | 0 |
| Italy | IT | 14 | 48.28 | 14 | 47.07 | 0 |
| Malta | MT | 15 | 45.69 | 15 | 45.28 | 0 |
| Croatia | HR | 16 | 44.76 | 18 | 43.17 | −2 |
| Latvia | LV | 17 | 44.62 | 16 | 43.91 | +1 |
| France | FR | 18 | 43.76 | 19 | 42.57 | −1 |
| Belgium | BE | 19 | 43.21 | 17 | 43.21 | +2 |
| Greece | EL | 20 | 36.99 | 20 | 35.89 | 0 |

**Figure 11**  
*Digital Euro Prospective Adoption Final Index Score: Arithmetic vs. Geometric Mean Aggregation (Bar Chart)*

![Figure 11: Digital Euro Prospective Adoption Final Index Score: Arithmetic vs. Geometric Mean Aggregation (Bar Chart)](figures/figure-11.png)

Upon analysis of these results, the aggregation method does not significantly impact the final scores. Geometric mean results showcase that the final scores are relatively stable and that the aggregation method does not drastically change the variability. Predictably, it penalizes countries with more unbalanced dimension scores. In terms of rankings, some fluctuations are observable at the bottom. The most significant changes are Croatia (HR), which drops two spots from 16 to 18, and Belgium (BE), which climbs two spots from 19 to 17. Latvia (LV) climbs one place from 17 to 16, and France (FR) drops one place from 18 to 19, showing more moderate shifts. Regarding these fluctuations, the most significant impacts of this change of aggregation methods are on Ireland, Croatia, Italy, and France, which all see their scores decrease by more than 1.10. Although their final rankings differ, these countries share a common characteristic: pronounced weaknesses in specific dimensions. Table 4 illustrates their sub-index scores, highlighting the areas where each country falls short.

**Table 4**  
*Eurozone Members With Weak Dimensions: Arithmetic vs. Geometric Mean Aggregation*

| ISO code | D1 – Digital Readiness and Capabilities | D2 – Access and Infrastructure | D3 – Digital Behavior and Preferences | D4 – Security and Trust | Score – arithmetic mean | Score – geometric mean | Decrease |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| FR | **26.77** | 53.21 | 38.62 | 56.46 | 43.76 | 42.57 | 1.19 |
| HR | 53.78 | **12.35** | 52.73 | 60.18 | 44.76 | 43.17 | 1.59 |
| IE | 62.50 | **33.10** | 56.96 | 66.98 | 54.89 | 53.28 | 1.61 |
| IT | 44.63 | 59.42 | **31.20** | 57.85 | 48.28 | 47.07 | 1.21 |

*Note.* Bold values mark each country’s weakest dimension.

Accordingly, in a future rollout, France could be limited by its digital skills and infrastructure (D1 – 26.77), while Italy could be limited by the behaviors and preferences of its citizens (D3 – 31.10). Meanwhile, Ireland (D2 – 33.10) and Croatia (D2 – 12.35) could be limited in their access and infrastructure, particularly the latter, for which this score represents the lowest score across all countries’ dimensional scores. However, if the impact of the geometric aggregation method does not hinder the validity of the results, its most prominent impact lies in the systematic downward bias it introduces. While some countries see no variation, none see their scores increase. Most significantly, the average decrease in member scores when switching from arithmetic to geometric mean is about 0.74 points.

The second part of the sensitivity analysis tests a distinct aspect of the methodology: the weighting scheme. Consequently, a Monte Carlo simulation (*n* = 10,000) is conducted by applying ±20% perturbations to the aggregation weights of the dimensions that compose the final index score. This simulation was repeated for each country, as presented in Figure 12.

**Figure 12**  
*Monte Carlo Simulation Results for Each Eurozone Member (Histogram)*

![Figure 12: Monte Carlo Simulation Results for Each Eurozone Member (Histogram)](figures/figure-12.png)

The overall trend of these simulations’ distributions reflects results highly concentrated around their mean values. Considering this lack of spread, illustrated by a very narrow and bell-shaped distribution, moderate variations in the weight structure do not substantially impact the Eurozone members’ index scores. Thus, perturbations reflecting potential fluctuations in the weighting of the dimensions, such as those arising from different impact hierarchies, do not substantially alter the results. This shows that even if one dimension impacted the adoption scores disproportionately (+20%), for instance, Access and Infrastructure (D2), the final distribution would be similar to the current mean results. This confirms the strong robustness of the index weighting scheme.

### 5.4. Limitations

Despite the desired rigor of the index research design, some limitations must be acknowledged, mainly related to choices around variable selection, data sourcing, and methodological choices.

The variable selection process is intentionally robust to limit biases. This means a trade-off through limitations in measuring non-included impacting factors, such as deeper behavioral biases and cultural attitudes toward innovation, mitigated through correlated proxies. Additionally, the still-evolving nature of the design of the digital euro prevents measuring how its design and features interact with adoption preferences, notably around privacy. On the methodological side, these variables are treated as equal due to the lack of empirical validation on impact assessment. Dimensions are equally important, although some factors are likely to weigh asymmetrically in empirical adoption dynamics. A Monte Carlo simulation is done to measure and mitigate this impact variation of variables. The sub-index structure mitigates the potential impact of data multiplicativity by grouping correlated and potentially interacting variables. However, no explicit modeling of interaction effects within sub-index scores is conducted. Furthermore, it is important to note that the choice of the min–max normalization (1–100) penalizes large or small gaps in data, producing significant score differences in some specific indicators (e.g., V5, V6).

Lastly, some missing data were imputed by Eurozone averages, introducing a minimal bias toward central tendency. This concerns a total of eight values among the 340 mobilized. This central bias is further amplified by the index’s comparative nature, not seeking absolute scores, which limits clear differentiation and the broader applicability of a universal scale. The limitation in results applicability is further amplified by the cross-sectional design, limiting the results’ validity to a specific time frame.

## 6. Conclusion

This paper aims to measure prospective adoption readiness levels across the Eurozone through an index. This was done to address the pressing question of heterogeneity surrounding digital euro adoption, a topic largely overlooked by the scientific and political communities.

At the EU-wide level, general weaknesses are recognized. A clear gap exists between the strong willingness to adopt the digital euro and weaker practical capacities. However, this paper most notably demonstrates that Eurozone members express disparities in readiness for adopting an rCBDC. Even if a general convergence around comparable readiness is identified, comparative differences persist at both ends of the spectrum. These disparities coalesce into five categories, ranging from high to minimal readiness levels. Through this classification, outliers were identified. Luxembourg is at the extremes of the index, shaping the best adoption readiness levels, and Greece is at the worst. Combining these categories with the multidimensional structure of the composite score enables the identification of weaknesses or strengths, referred to as comparative advantages and disadvantages. This layered architecture provides a full-scope view of adoption prospects, enabling the analysis to theoretically answer how the rollout would proceed and why adoption trajectories would differ. Thus, alongside overall score outliers, sub-index outliers were also revealed. Among the numerous disparities identified, Germany exhibited weakness in the Digital Behavior and Preferences dimension (D3) due to citizens’ payment habits, while Latvia showcased substantial deficiencies in Digital Readiness and Capabilities (D1), particularly in digital skills.

Through these results, the prospective value of this analysis becomes clear, highlighting an essential step to be taken before the rollout of the rCBDC. These results, first, can encourage the design of responses to specific weak spots across members and dimensions. As each member’s situation differs, Eurozone heterogeneity shapes diverse situations that can only be addressed with tailored solutions. Then, the index can likewise serve as a tool to identify different trial scenarios for pilot programs. A coordinated rollout with targeted intervention would prevent early-adopting countries from gaining an excessive head start and allow lower-readiness countries the necessary time and support to catch up. If such disparities are not mitigated, there is a clear risk of uneven adoption and exacerbation of the current divides. Highly prepared countries could develop ahead while less ready states remain slow to adopt, potentially fragmenting the effectiveness of the digital euro. Thus, a successful rollout will depend on a more uniform level of preparedness. Such results can be achieved by closing the readiness gap, uplifting lower-tier countries, and addressing specific comparative weaknesses.

If the digital euro stands to fulfill its promise of a truly inclusive and unified digital currency, benefiting all the Eurozone equally, disparities in adoption readiness among its members need to be addressed.

## References

### Primary Sources

Asllani, A., Dell’Anno, R., & Schneider, F. (2022). *Mapping the informal economy around the world with an enhanced MIMIC approach: New estimates for 110 countries from 1997–2022* [Working paper]. CESifo. Retrieved April 27, 2025, from <https://www.cesifo.org/en/publications/2024/working-paper/mapping-informal-economy-around-world-enhanced-mimic-approach-new>

Demirgüç-Kunt, A., Klapper, L., Singer, D., & Ansar, S. (2022). *Financial inclusion, digital payments, and resilience in the age of COVID-19*. World Bank. <https://documents1.worldbank.org/curated/en/099818107072234182/pdf/IDU06a834fe908933040670a6560f44e3f4d35b7.pdf>

Economist Intelligence Unit. (2023). *Democracy index 2023*. <https://www.eiu.com/n/campaigns/democracy-index-2023/>

European Central Bank. (2020). *Report on a digital euro*. <https://www.ecb.europa.eu/euro/html/digitaleuro-report.en.html>

European Central Bank. (2021). *Eurosystem report on the public consultation on a digital euro*. <https://www.ecb.europa.eu/euro/digital_euro/html/pubcon.en.html>

European Central Bank. (2022). *Study on the payment attitudes of consumers in the euro area (SPACE 2022)*. <https://www.ecb.europa.eu/stats/ecb_surveys/space/html/ecb.spacereport202212~783ffdf46e.en.html>

European Central Bank. (2023). *Number of offices, euro area* [Data set]. ECB Data Portal. Retrieved April 25, 2025, from <https://data.ecb.europa.eu/data/datasets/SSI/SSI.A.U2.122C.N40.1.A1.Z0Z.Z>

European Central Bank. (2024). *Progress on the preparation phase of a digital euro: Second progress report*. <https://www.ecb.europa.eu/press/pr/date/2024/html/ecb.pr241202~d0b19e5e1b.en.html>

European Central Bank. (2025). *Liquidity coverage ratio, significant institutions (SUP)* [Data set]. ECB Data Portal. Retrieved April 25, 2025, from <https://data.ecb.europa.eu/data/datasets/SUP/SUP.Q.B01.W0._Z.I3017._T.SII._Z._Z._Z.PCT.C>

European Commission. (2021). *Eurobarometer 518: Digital rights and principles* [Data set]. data.europa.eu. <https://data.europa.eu/data/datasets/s2270_96_1_518_eng?locale=en>

European Commission. (2022a). *Digital Economy and Society Index (DESI)*. Shaping Europe’s Digital Future. <https://digital-strategy.ec.europa.eu/en/policies/desi>

European Commission. (2022b). *Flash Eurobarometer FL509: Retail financial services and products*. <https://europa.eu/eurobarometer/surveys/detail/2666>

European Commission. (2023a). *Flash Eurobarometer FL525: Monitoring the level of financial literacy in the EU*. <https://europa.eu/eurobarometer/surveys/detail/2953>

European Commission. (2023b). *Proposal for a regulation of the European Parliament and of the Council on the establishment of the digital euro*. EUR-Lex. <https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:52023PC0369>

European Parliament. (2024). *Legislative train schedule: Digital euro*. <https://www.europarl.europa.eu/legislative-train/theme-an-economy-that-works-for-people/file-digital-euro>

European Parliament Committee on Economic and Monetary Affairs. (2023). *On the proposal for a regulation of the European Parliament and of the Council on the establishment of the digital euro (COM(2023)0369 – C9-0219/2023 – 2023/0212(COD))*. <https://www.europarl.europa.eu/doceo/document/ECON-PR-758954_EN.pdf>

Eurostat. (2025a). *Gross domestic product (GDP) and main components (output, expenditure and income)* [Data set]. Retrieved April 25, 2025, from <https://ec.europa.eu/eurostat/databrowser/view/nama_10_gdp/default/table?lang=en>

Eurostat. (2025b). *Real GDP per capita* [Data set]. Retrieved April 25, 2025, from <https://ec.europa.eu/eurostat/databrowser/view/sdg_08_10/default/table?lang=en>

IMD. (2024). *World digital competitiveness ranking*. <https://www.imd.org/centers/wcc/world-competitiveness-center/rankings/world-digital-competitiveness-ranking/>

Institute for Economics & Peace. (2024). *Global peace index 2024*. <https://www.economicsandpeace.org/wp-content/uploads/2024/06/GPI-2024-web.pdf>

International Telecommunication Union. (2024). *Global cybersecurity index 2024*. <https://www.itu.int/dms_pub/itu-d/opb/hdb/d-hdb-gci.01-2024-pdf-e.pdf>

OECD. (2024). *2023 OECD digital government index*. <https://www.oecd.org/en/publications/2023-oecd-digital-government-index_1a89ed5e-en.html>

OECD & European Commission Joint Research Centre. (2008). *Handbook on constructing composite indicators: Methodology and user guide*. OECD Publishing. <https://www.oecd.org/content/dam/oecd/en/publications/reports/2008/08/handbook-on-constructing-composite-indicators-methodology-and-user-guide_g1gh9301/9789264043466-en.pdf>

Panetta, F. (2021, July 14). *Preparing for the euro’s digital future*. The ECB Blog. <https://www.ecb.europa.eu/press/blog/date/2021/html/ecb.blog210714~6bfc156386.en.html>

People’s Bank of China. (2021). *Progress of research & development of e-CNY in China* [Report by the Working Group on E-CNY Research and Development]. <http://www.pbc.gov.cn/en/3688110/3688172/4157443/4293696/2021071614584691871.pdf>

Publications Office of the European Union. (2021). *data.europa.eu data quality guidelines*. Retrieved April 10, 2025, from <https://op.europa.eu/en/publication-detail/-/publication/b601d9cc-b3c0-11ec-9d96-01aa75ed71a1/language-en>

Rodríguez-Pose, A., Dijkstra, L., & Poelman, H. (2023). *The geography of EU discontent and the regional development trap* (Working Paper 03/2023). European Commission. <https://doi.org/10.2776/164290>

Theal, J., & Dvorak, D. (2024). *An index of digital financial participation for EU countries: Where does Luxembourg stand?* (Cahier d’études No. 191). Banque centrale du Luxembourg. Retrieved April 27, 2025, from <https://www.bcl.lu/fr/publications/cahiers_etudes/191/index.html>

United Nations Development Programme. (2022). *Technical note 1: Human development index*. <https://hdr.undp.org/sites/default/files/2021-22_HDR/hdr2021-22_technical_notes.pdf>

United Nations Development Programme. (2024). *2024 global multidimensional poverty index (MPI)*. <https://hdr.undp.org/content/2024-global-multidimensional-poverty-index-mpi#/indicies/MPI>

World Bank Group. (2025). *GDP (current US$)* [Data set]. World Bank Open Data. Retrieved April 24, 2025, from <https://data.worldbank.org/indicator/NY.GDP.MKTP.CD?locations=XC>

### Secondary Sources

Ampudia, M., Cooper, R., Le Blanc, J., & Zhu, G. (2018). *MPC heterogeneity in Europe: Sources and policy implications* (NBER Working Paper). National Bureau of Economic Research.

Auer, R., & Böhme, R. (2020). The technology of retail central bank digital currency. *BIS Quarterly Review*, March, 85–100.

Auer, R., Frost, J., Gambacorta, L., Monnet, C., Rice, T., & Shin, H. S. (2022). Central bank digital currencies: Motives, economic implications, and the research frontier. *Annual Review of Economics, 14*(1), 697–721.

Barresi, R. G. (2023). La confidentialité des paiements : du XVIIIe siècle à l’euro numérique. *Revue d’économie financière, 149*(1), 257–269.

Bijlsma, M., Jonker, N., & Reijerink, J. (2023). What triggers consumer adoption of central bank digital currency? *Journal of Financial Services Research, 65*(1), 1–40.

Bordo, M. D. (2021). *Central bank digital currency in historical perspective: Another crossroad in monetary history* (NBER Working Paper). National Bureau of Economic Research.

Davis, F. D. (1989). Perceived usefulness, perceived ease of use, and user acceptance of information technology. *MIS Quarterly, 13*(3), 319–340.

De Sèze, N. (2023). Monnaies numériques de banque centrale : une mise en perspective des travaux à travers le monde. *Revue d’économie financière, 149*(1), 91–105.

Dionysopoulos, L., Marra, M., & Urquhart, A. (2023). Central bank digital currencies: A critical review. *SSRN Electronic Journal*.

Infante, S., Kim, K., Orlik, A., Silva, A. F., & Tetlow, R. (2023). *Retail central bank digital currencies: Implications for banking and financial stability* (Finance and Economics Discussion Series No. 2023-072). Board of Governors of the Federal Reserve System.

Kantar Public. (2022). *Study on new digital payment methods*.

Keister, T., & Sanches, D. R. (2021). *Should central banks issue digital currency?*

Larue, L., Fontan, C., & Sandberg, J. (2020). The promises and perils of central bank digital currencies. *Revue de la régulation. Capitalisme, institutions, pouvoirs, 28*.

León, C., Moreno, J. F., & Soramäki, K. (2024). Simulating the adoption of a retail CBDC. *Jahrbücher für Nationalökonomie und Statistik, 245*(4–5), 401–433. <https://doi.org/10.1515/jbnst-2024-0002>

Luis, [initials]. (2023). [Full reference missing from the original reference list; to be supplied by the author.]

Maryaningsih, N., Nazara, S., Kacaribu, F. N., & Juhro, S. M. (2022). Central bank digital currency: What factors determine its adoption? *Buletin Ekonomi Moneter dan Perbankan, 25*(1), 1–24.

Mikhalev, I., Burchardi, K., Struchkov, I., Song, B., & Gross, J. (2021). *CBDC tracker*.

Mooij, A. A. M. (2021). *European Central Bank digital currency: The digital euro*.

Morales-Resendiz, R., Ponce, J., Picardo, P., Velasco, A., Chen, B., Sanz, L., Guiborg, G., Segendorff, B., Vasquez, J. L., Arroyo, J., Aguirre, I., Haynes, N., Panton, N., Griffiths, M., Pieterz, C., & Hodge, A. (2021). Implementing a retail CBDC: Lessons learned and key insights. *Latin American Journal of Central Banking, 2*(1), Article 100022.

Muriel, R. (2014). *Wealth and income in the euro area: Heterogeneity in households’ behaviours?* (Working Paper Series). European Central Bank.

Náñez Alonso, S. L., Jorge-Vazquez, J., & Reier Forradellas, R. F. (2021). Central banks digital currency: Detection of optimal countries for the implementation of a CBDC and the implication for payment industry open innovation. *Journal of Open Innovation: Technology, Market, and Complexity, 7*(1), Article 72.

Ozili, P. K. (2022). Central bank digital currency research around the world: A review of literature. *Journal of Money Laundering Control, 26*(2).

Pfister, C. (2024). For a political economy of central bank digital currency. *Revue d’économie politique, 134*(4), 525–551.

Prodan, S., Konhäusner, P., Dan-Cristian, D., Lazaroiu, G., & Marincean, L. (2024). The rise in popularity of central bank digital currencies: A systematic review. *Heliyon, 10*(9).

Rogers, E. M. (1962). *Diffusion of innovations*. Free Press.

Shapoval, Y. (2020). Central bank digital currencies: Experience of pilot projects and conclusions for the NBU. *Economy and Forecasting*, (4), 103–121.

Shkliar, A. (2020). The phenomenon of central banks’ digital currencies (CBDC): Key attributes and implementation perspectives. *Ukrainian Society, 2020*(1), 123–137.

Vives, X. (2019). Digital disruption in banking. *Annual Review of Financial Economics, 11*(1), 243–272.

Xin, B., & Jiang, K. (2023). Central bank digital currency and the effectiveness of negative interest rate policy: A DSGE analysis. *Research in International Business and Finance, 64*, Article 101901.

Yang, J., & Zhou, G. (2022). A study on the influence mechanism of CBDC on monetary policy: An analysis based on e-CNY. *PLOS ONE, 17*(7), Article e0268471.

Zamora-Pérez, A., & Nocciola, L. (2024). Consumer demand for central bank digital currency as a means of payment. *Research Bulletin*, (122). European Central Bank.

---

[^1]: This report is a secondary source, included in the literature review to address the novel nature of retail CBDC adoption research and to benefit from key insights gained through the pilot testing of the e-CNY.
[^2]: See [Appendix A](appendix/A-tables.md) (Table A1 – Selection of the Variables for Digital Euro Adoption Measurement) for an in-depth explanation of the dimensions, variable definitions, impact rationale, scoring method, and reference links.
[^3]: Refer to [Appendix A](appendix/A-tables.md) (Table A2 – Data Criteria Verification Rationale) for an in-depth explanation of the verification procedure.
[^4]: Refer to [Appendix A](appendix/A-tables.md) (Table A3 – Dataset Verification) for the results of this verification procedure.
[^5]: Refer to Table 1 for the full data classification.
[^6]: See [Appendix B](appendix/B-equations.md) (Example 1 – Min–Max Normalization) for the min–max rescaling formula and examples.
[^7]: This methodological choice is made for practical, harmonization, and comparability reasons. As recommended, a Monte Carlo robustness check was performed to ensure that results were not unduly sensitive (OECD & European Commission Joint Research Centre, 2008, pp. 54–56). However, no alternative ordinal data treatment checks are tested, as discussed in the methodological limitations section.
[^8]: The chart data measurement software “automeris.io” is used to retrieve the numerical values.
[^9]: Refer to [Appendix B](appendix/B-equations.md) (Example 2) for examples of the weighting scheme for the sub-index and final index scores.
[^10]: Microsoft Excel and Palisade’s @RISK software were used to conduct the Monte Carlo simulation.
[^11]: Refer to [Appendix C](data/README.md) (Datasheet 19) for the raw data on GDP and GDP per capita.
[^12]: This correlation was calculated using Excel’s built-in Pearson correlation coefficient function.
[^13]: See [Appendix C](data/README.md) (Datasheets 20–24) for detailed scores across dimensions and variables.
[^14]: Refer to [Appendix D](appendix/D-visual-representations.md) (Visual Representation 1) for the individual sub-index profiles of Eurozone members.