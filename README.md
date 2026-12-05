# Pharma Regulatory, Pharmacovigilance & Drug Repurposing Knowledge Graph

[![Ontology & SHACL Regulatory CI Gate](https://github.com/neurozeljko-kg/01-pharma-snomed-idmp-kg/actions/workflows/kg-ci-validation.yml/badge.svg)](https://github.com/neurozeljko-kg/01-pharma-snomed-idmp-kg/actions/workflows/kg-ci-validation.yml)
![BFO 2020](https://img.shields.io/badge/Upper_Ontology-BFO_2020_(OBO_Foundry)-1E3A8A?style=for-the-badge)
![OWL 2 RL](https://img.shields.io/badge/Reasoning-OWL_2_DL%2FRL_%7C_Property_Chains-0F766E?style=for-the-badge)
![RDF-star](https://img.shields.io/badge/Provenance-RDF--star_%2F_PROV--O-7C3AED?style=for-the-badge)
![SHACL](https://img.shields.io/badge/Governance-SHACL_Regex_%26_Quarantine_Gate-B91C1C?style=for-the-badge)
![GraphDB](https://img.shields.io/badge/Triple_Store-Ontotext_GraphDB_11.5_%7C_Python_rdflib-EA580C?style=for-the-badge)
![Standards](https://img.shields.io/badge/Standards-ISO_IDMP_%7C_SNOMED_CT_%7C_NDC%2FNPI%2FHIPAA-0369A1?style=for-the-badge)

## Executive Summary

Production-grade **neuro-symbolic Knowledge Graph and automated semantic ETL pipeline** engineered for cross-jurisdictional pharmaceutical regulatory compliance (EMA & FDA), automated pharmacovigilance, mechanism-of-action drug repurposing, and clinical payer prior-authorization triage.

Unlike purely statistical LLM pipelines or manual triple-store imports that overlook regulatory identifier formatting, this architecture enforces **verifiable symbolic reasoning and automated CI/CD governance** across four complementary layers:
1. **OBO Foundry BFO 2020 & OWL 2 DL/RL Deductive Inference:** Anchors domain classes to canonical Basic Formal Ontology IRIs (`obo:BFO_0000040`, `obo:BFO_0000016`, `obo:BFO_0000031`), enforces strict class disjointness (`owl:AllDisjointClasses`), and executes multi-hop **OWL 2 property chains (`owl:propertyChainAxiom`)** alongside defined equivalence axioms to classify `CYP3A4` drug-drug interaction risks, deduce `JAK1` therapeutic repurposing candidates, and triage compliant prior-authorization claims.
2. **Statement-Level Epistemic Provenance (`RDF-star` & `PROV-O`):** Binds empirical confidence scores, clinical trial phases, and regulatory assessment citations directly to biochemical assertions (`<< s p o >>`) in dedicated Turtle-star statements (`ontology/pharma-provenance-star.ttls`) without blank-node reification overhead.
3. **Closed-World Regex SHACL Governance & Quarantine Pipeline (`SHACL` + `pySHACL`):** Enforces strict ISO IDMP (`^EU-[0-9]{5}-[0-9]{4}$`), US FDA NDC (`^[0-9]{4,5}-[0-9]{3,4}-[0-9]{1,2}$`), and 10-digit CMS NPI (`^[0-9]{10}$`) format constraints. Programmatic Python ETL (`pipeline/build_and_validate_kg.py`) validates incoming regulatory CSV batches prior to GraphDB REST ingestion and isolates non-compliant payloads into `data/quarantine_batch.ttl`.
4. **Continuous Ontology Integration (`GitHub Actions CI`):** Runs automated ontology parsing and SHACL regression gates on every repository push via `.github/workflows/kg-ci-validation.yml`.

---

## Neuro-Symbolic Architecture & Automated ETL Pipeline

```mermaid
flowchart LR
    subgraph Authoring["1. Ontology Engineering & Batch Input"]
        A1["Protégé 5.6<br/>BFO 2020 & OWL 2 Property Chains"]
        A2["data/raw_pharma_batch.csv<br/>EMA & FDA Batch Submissions"]
    end

    subgraph ETL["2. Programmatic Python ETL & Quarantine"]
        B1["pipeline/build_and_validate_kg.py<br/>rdflib + pySHACL Regex Gate"]
        B2["data/validated_batch.ttl<br/>RDF + RDF-star Provenance"]
        B3["data/quarantine_batch.ttl<br/>Blocked Regulatory Payloads"]
    end

    subgraph Engine["3. Ontotext GraphDB 11.5 Repository"]
        C1[("pharma-snomed-idmp<br/>OWL2-RL Reasoner")]
        C2["SHACL Validation Gate<br/>rdf4j:SHACLShapeGraph"]
        C3["RDF-star Provenance Layer<br/>pharma-provenance-star.ttls"]
    end

    subgraph Consumption["4. Clinical & Regulatory Audit"]
        D1["SPARQL-star & DDI Queries<br/>Pharmacovigilance & Payer Triage"]
        D2["Visual Graph Explorer<br/>Multi-Hop Topology Audit"]
    end

    A1 -->|"ontology/pharma-core.ttl"| C1
    A2 --> B1
    B1 -->|"Conforms: True"| B2
    B1 -->|"Conforms: False"| B3
    B2 -->|"REST API POST"| C1
    C2 -->|"Enforces MPID, NDC & NPI Regex"| C1
    C3 -->|"<< s p o >> Annotations"| C1
    C1 --> D1
    C1 --> D2
```

---

## Repository Structure

```text
01-pharma-snomed-idmp-kg/
├── .github/
│   └── workflows/
│       └── kg-ci-validation.yml           # Automated GitHub Actions ontology & SHACL CI gate
├── .gitignore                             # Excludes local virtual environments and OS artifacts
├── README.md                              # Enterprise architecture documentation, matrices, and ADRs
├── 04-graphdb-visual-graph.png            # Verified GraphDB 11.5 multi-hop visual topology
├── requirements.txt                       # Python semantic stack (rdflib, pyshacl)
├── data/
│   ├── raw_pharma_batch.csv               # Batch regulatory input (valid + malformed test cases)
│   ├── validated_batch.ttl                # SHACL-approved RDF & RDF-star triples ready for GraphDB
│   └── quarantine_batch.ttl               # Isolated non-compliant records blocked by SHACL
├── ontology/
│   ├── pharma-core.ttl                    # BFO 2020 (OBO IRIs), OWL 2 RL property chains & ABox
│   └── pharma-provenance-star.ttls        # RDF-star statement-level epistemic provenance triples
├── pipeline/
│   └── build_and_validate_kg.py           # Automated CSV-to-RDF ETL, pySHACL gate & GraphDB push
└── queries/
    ├── sparql-star-provenance.rq          # SPARQL-star audit query for RDF-star statement metadata
    ├── sparql-polypharmacy-ddi-audit.rq   # Analytical GROUP BY / HAVING CYP450 DDI risk query
    └── shacl-regulatory-gate.ttl          # Closed-world SHACL shapes with regex format rules
```

---

## 1. BFO 2020 (OBO Foundry) & Domain Schema Matrix

All domain classes subclass canonical **Basic Formal Ontology (BFO 2020)** IRIs (`http://purl.obolibrary.org/obo/`) and are governed by an explicit `owl:AllDisjointClasses` axiom to prevent semantic drift between physical biochemical entities, biological dispositions, and administrative healthcare records.

### 1.1 Class Hierarchy & Regulatory Alignment

| BFO 2020 OBO IRI | BFO Category | Domain Class (`:`) | Regulatory / Clinical Standard | Instantiated Individuals |
| :--- | :--- | :--- | :--- | :--- |
| `obo:BFO_0000040` | `MaterialEntity` | `:MedicinalProduct` | **ISO IDMP** (`:hasMPID`), **US FDA** (`:hasNDC`) | `:Lipitor_20mg_Tablet`, `:Rinvoq_15mg_Tablet` |
| `obo:BFO_0000040` | `MaterialEntity` | `:ChemicalEntity` | Active Pharmaceutical Ingredient (API) | `:Atorvastatin_Molecule`, `:Upadacitinib_Molecule` |
| `obo:BFO_0000040` | `MaterialEntity` | `:MetabolicEnzyme` | Hepatic Cytochrome P450 System | `:CYP3A4` |
| `obo:BFO_0000040` | `MaterialEntity` | `:TargetProtein` | Human Kinase / Receptor Target | `:JAK1_Kinase` |
| `obo:BFO_0000040` | `MaterialEntity` | `:HealthcareProvider` | **US CMS NPI** Registry (`:hasNPI`) | `:Dr_Smith_Clinic` (`1234567893`) |
| `obo:BFO_0000016` | `Disposition` | `:AutoimmuneDisease` | **SNOMED CT** Concept ID (`:snomedCode`) | `:Rheumatoid_Arthritis` (`69896004`) |
| `obo:BFO_0000031` | `GenericallyDependentContinuant` | `:PriorAuthorizationRequest` | **HIPAA** Safe Harbor De-identification | `:PA_Req_2026_001` |

### 1.2 Object & Data Property Specifications

| Property IRI | Type | Domain | Range | Semantic Role |
| :--- | :--- | :--- | :--- | :--- |
| `:hasActiveIngredient` | `owl:ObjectProperty` | `:MedicinalProduct` | `:ChemicalEntity` | Links finished drug product to active molecule |
| `:metabolizedBy` | `owl:ObjectProperty` | `:ChemicalEntity` | `:MetabolicEnzyme` | Models hepatic metabolic clearance pathway |
| `:targetsProtein` | `owl:ObjectProperty` | `:ChemicalEntity` | `:TargetProtein` | Captures pharmacodynamic binding target |
| `:associatedWithDisease` | `owl:ObjectProperty` | `:TargetProtein` | `:Disease` | Links molecular target to disease pathophysiology |
| `:modulatesTarget` | `owl:ObjectProperty` | `:MedicinalProduct` | `:TargetProtein` | Inferred via property chain (`:hasActiveIngredient` $\circ$ `:targetsProtein`) |
| `:potentialTherapeuticIndication` | `owl:ObjectProperty` | `:MedicinalProduct` | `:Disease` | Inferred via property chain (`:modulatesTarget` $\circ$ `:associatedWithDisease`) |
| `:forProduct` | `owl:ObjectProperty` | `:PriorAuthorizationRequest` | `:MedicinalProduct` | Associates payer claim with requested drug |
| `:forDiagnosis` | `owl:ObjectProperty` | `:PriorAuthorizationRequest` | `:Disease` | Associates payer claim with clinical indication |
| `:prescribedBy` | `owl:ObjectProperty` | `:PriorAuthorizationRequest` | `:HealthcareProvider` | Links claim to licensed prescriber entity |
| `:hasMPID` | `owl:DatatypeProperty` | `:MedicinalProduct` | `xsd:string` | ISO 11615 Medicinal Product Identifier (`^EU-[0-9]{5}-[0-9]{4}$`) |
| `:hasNDC` | `owl:DatatypeProperty` | `:MedicinalProduct` | `xsd:string` | US FDA National Drug Code (`^[0-9]{4,5}-[0-9]{3,4}-[0-9]{1,2}$`) |
| `:hasNPI` | `owl:DatatypeProperty` | `:HealthcareProvider` | `xsd:string` | US 10-digit National Provider Identifier (`^[0-9]{10}$`) |
| `:snomedCode` | `owl:DatatypeProperty` | `:Disease` | `xsd:string` | SNOMED CT clinical terminology identifier |
| `:hipaaDeidentified` | `owl:DatatypeProperty` | `:PriorAuthorizationRequest` | `xsd:boolean` | Confirms PHI removal per HIPAA privacy rule |
| `:confidenceScore` | `owl:DatatypeProperty` | RDF-star Triple | `xsd:decimal` | Epistemic reliability score (`0.00`–`1.00`) |
| `:clinicalPhase` | `owl:DatatypeProperty` | RDF-star Triple | `xsd:string` | Clinical validation stage (e.g., Phase IV) |

---

## 2. Automated OWL 2 DL/EL/RL Deductive Reasoning & Property Chains

### 2.1 Compositional Property Chains (`owl:propertyChainAxiom`)

To eliminate redundant manual assertions between finished medicinal products and disease indications, the ontology materializes multi-hop molecular paths automatically:
- **Target Modulation Chain:** `:hasActiveIngredient` $\circ$ `:targetsProtein` $\rightarrow$ `:modulatesTarget`
- **Therapeutic Indication Chain:** `:modulatesTarget` $\circ$ `:associatedWithDisease` $\rightarrow$ `:potentialTherapeuticIndication`

### 2.2 Defined Equivalent Classes (`owl:equivalentClass`)

The ontology defines three **equivalent classes (`owl:equivalentClass`)** that allow automated reasoners (HermiT in Protégé and `OWL2-RL` in GraphDB) to infer risk profiles, therapeutic repurposing opportunities, and payer adjudication outcomes without hardcoded `if/else` rules:

| Defined Class | OWL 2 Axiom Pattern (Manchester Syntax) | Multi-Hop Traversal Path | Inferred Individual | Automated Outcome |
| :--- | :--- | :--- | :--- | :--- |
| `:CYP3A4_HighRisk_Drug` | `:MedicinalProduct and (:hasActiveIngredient some (:metabolizedBy value :CYP3A4))` | `Lipitor_20mg_Tablet` → `Atorvastatin_Molecule` → `CYP3A4` | `:Lipitor_20mg_Tablet` | Flagged for hepatic DDI monitoring |
| `:RepurposingCandidate_Drug` | `:MedicinalProduct and (:potentialTherapeuticIndication value :Rheumatoid_Arthritis)` | `Rinvoq_15mg_Tablet` → `Upadacitinib_Molecule` → `JAK1_Kinase` → `Rheumatoid_Arthritis` | `:Rinvoq_15mg_Tablet` | Prioritized as JAK1 therapeutic candidate via property chain |
| `:PriorAuth_AutoApproved_Request` | `:PriorAuthorizationRequest and (:forProduct some :MedicinalProduct) and (:forDiagnosis some :Disease) and (:prescribedBy some :HealthcareProvider)` | `PA_Req_2026_001` → (`Rinvoq_15mg_Tablet` + `Rheumatoid_Arthritis` + `Dr_Smith_Clinic`) | `:PA_Req_2026_001` | Eligible for straight-through payer approval |

---

## 3. Visual Knowledge Graph Topology (GraphDB Workbench)

The graph below illustrates the materialized and inferred semantic network inside Ontotext GraphDB 11.5 (`pharma-snomed-idmp` repository), spanning medicinal products, molecular ingredients, enzymatic/protein targets, SNOMED-coded pathology, and provider-backed prior authorization claims.

![GraphDB Visual Graph](04-graphdb-visual-graph.png)

---

## 4. RDF-star Statement-Level Provenance & SPARQL-star Audit

### 4.1 RDF-star Epistemic Annotation Pattern (`ontology/pharma-provenance-star.ttls`)

To track scientific evidence quality without cluttering the graph with RDF 1.1 blank-node reification (`rdf:Statement`), biochemical assertions are annotated directly as quoted triples:

```turtle
PREFIX : [http://neurozeljko.org/ontologies/pharma-snomed-idmp#](http://neurozeljko.org/ontologies/pharma-snomed-idmp#)
PREFIX prov: [http://www.w3.org/ns/prov#](http://www.w3.org/ns/prov#)
PREFIX xsd: [http://www.w3.org/2001/XMLSchema#](http://www.w3.org/2001/XMLSchema#)

<< :Atorvastatin_Molecule :metabolizedBy :CYP3A4 >>
    :confidenceScore "0.98"^^xsd:decimal ;
    :clinicalPhase "Phase IV Pharmacovigilance"^^xsd:string ;
    prov:wasDerivedFrom "EMA/CHMP Assessment Report 2026"^^xsd:string .
```

### 4.2 SPARQL-star Provenance Audit Query (`queries/sparql-star-provenance.rq`)

```sparql
PREFIX : [http://neurozeljko.org/ontologies/pharma-snomed-idmp#](http://neurozeljko.org/ontologies/pharma-snomed-idmp#)
PREFIX prov: [http://www.w3.org/ns/prov#](http://www.w3.org/ns/prov#)

SELECT ?drug ?mpid ?ndc ?molecule ?enzyme ?confidence ?phase ?source
WHERE {
    << ?molecule :metabolizedBy ?enzyme >>
        :confidenceScore ?confidence ;
        :clinicalPhase ?phase ;
        prov:wasDerivedFrom ?source .
    OPTIONAL {
        ?drug :hasMPID ?mpid ;
              :hasNDC ?ndc .
    }
}
```

### 4.3 Verified GraphDB Execution Output

| drug | mpid | ndc | molecule | enzyme | confidence | phase | source |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `:Lipitor_20mg_Tablet` | `"EU-10088-0002"` | `"0071-0156-23"` | `:Atorvastatin_Molecule` | `:CYP3A4` | `"0.98"^^xsd:decimal` | `"Phase IV Pharmacovigilance"` | `"EMA/CHMP Assessment Report 2026"` |

### 4.4 Polypharmacy CYP450 Risk Aggregation (`queries/sparql-polypharmacy-ddi-audit.rq`)

```sparql
PREFIX : [http://neurozeljko.org/ontologies/pharma-snomed-idmp#](http://neurozeljko.org/ontologies/pharma-snomed-idmp#)
PREFIX prov: [http://www.w3.org/ns/prov#](http://www.w3.org/ns/prov#)

SELECT ?enzyme (COUNT(DISTINCT ?drug) AS ?coMedicatedHighRiskCount) (AVG(?confidence) AS ?meanEvidenceConfidence)
WHERE {
    ?drug a :CYP3A4_HighRisk_Drug ;
          :hasActiveIngredient ?molecule .
    << ?molecule :metabolizedBy ?enzyme >>
        :confidenceScore ?confidence ;
        prov:wasDerivedFrom ?source .
    FILTER(?confidence >= 0.85)
}
GROUP BY ?enzyme
HAVING (COUNT(DISTINCT ?drug) >= 1)
ORDER BY DESC(?meanEvidenceConfidence)
```

---

## 5. SHACL Closed-World Regex Gate & Quarantine Pipeline

While OWL 2 operates under the **Open-World Assumption (OWA)**—where missing data is treated as merely unknown rather than invalid—regulatory submissions require strict **Closed-World Assumption (CWA)** validation. The SHACL shape graph (`queries/shacl-regulatory-gate.ttl`) enforces both cardinality and strict regular-expression formatting across medicinal products and prescribers.

### 5.1 SHACL NodeShape Specifications (`queries/shacl-regulatory-gate.ttl`)

```turtle
PREFIX : [http://neurozeljko.org/ontologies/pharma-snomed-idmp#](http://neurozeljko.org/ontologies/pharma-snomed-idmp#)
PREFIX sh: [http://www.w3.org/ns/shacl#](http://www.w3.org/ns/shacl#)
PREFIX xsd: [http://www.w3.org/2001/XMLSchema#](http://www.w3.org/2001/XMLSchema#)

:MedicinalProductRegulatoryShape a sh:NodeShape ;
    sh:targetClass :MedicinalProduct ;
    sh:property [
        sh:path :hasMPID ;
        sh:minCount 1 ;
        sh:maxCount 1 ;
        sh:datatype xsd:string ;
        sh:pattern "^EU-[0-9]{5}-[0-9]{4}$" ;
        sh:message "REGULATORY BLOCK: Invalid or missing ISO IDMP MPID (expected ^EU-XXXXX-XXXX$)." ;
    ] ;
    sh:property [
        sh:path :hasNDC ;
        sh:minCount 1 ;
        sh:maxCount 1 ;
        sh:datatype xsd:string ;
        sh:pattern "^[0-9]{4,5}-[0-9]{3,4}-[0-9]{1,2}$" ;
        sh:message "REGULATORY BLOCK: Invalid or missing US FDA National Drug Code (NDC)." ;
    ] ;
    sh:property [
        sh:path :hasActiveIngredient ;
        sh:minCount 1 ;
        sh:class :ChemicalEntity ;
        sh:message "REGULATORY BLOCK: MedicinalProduct must link to at least one ChemicalEntity." ;
    ] .

:HealthcareProviderShape a sh:NodeShape ;
    sh:targetClass :HealthcareProvider ;
    sh:property [
        sh:path :hasNPI ;
        sh:minCount 1 ;
        sh:datatype xsd:string ;
        sh:pattern "^[0-9]{10}$" ;
        sh:message "REGULATORY BLOCK: Prescriber requires a valid 10-digit CMS NPI identifier." ;
    ] .
```

### 5.2 Programmatic Execution & Quarantine Output (`pipeline/build_and_validate_kg.py`)

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python pipeline/build_and_validate_kg.py
```

Verified execution output isolating malformed batch records (`data/quarantine_batch.ttl`) while admitting validated payloads (`data/validated_batch.ttl`):

```text
[PASS] Simvastatin_40mg_Tablet -> Admitted to validated KG
[PASS] Tofacitinib_5mg_Tablet -> Admitted to validated KG
[PASS] Midazolam_7_5mg_Tablet -> Admitted to validated KG
[QUARANTINED] Unregistered_Test_Compound_X -> Blocked by SHACL regulatory gate

Summary: 3 records validated, 1 records quarantined.
```

### 5.3 GraphDB Transactional Rejection Behavior

Attempting to insert an incomplete `:MedicinalProduct` payload directly into GraphDB triggers an immediate `SHACL validation failed` rollback prior to database commit:

```text
org.eclipse.rdf4j.repository.RepositoryException: SHACL validation failed:
Focus Node: [http://neurozeljko.org/ontologies/pharma-snomed-idmp#Unregistered_Drug_X](http://neurozeljko.org/ontologies/pharma-snomed-idmp#Unregistered_Drug_X)
Path: [http://neurozeljko.org/ontologies/pharma-snomed-idmp#hasNDC](http://neurozeljko.org/ontologies/pharma-snomed-idmp#hasNDC)
Message: REGULATORY BLOCK: Missing mandatory US FDA National Drug Code (NDC).
```

---

## 6. Deployment & Reproduction Guide (GraphDB 11.5 & Python ETL)

1. **Create GraphDB Repository:**
   - Open Ontotext GraphDB Workbench → **Setup** → **Repositories** → **Create new repository** (`GraphDB Repository`).
   - Set **Repository ID** to `pharma-snomed-idmp`.
   - Select **Ruleset:** `OWL2-RL (Optimized)` and check **Enable SHACL validation**.
2. **Import Ontology Schema & RDF-star Provenance:**
   - Navigate to **Import** → **Upload RDF files** → select `ontology/pharma-core.ttl` and `ontology/pharma-provenance-star.ttls`, then import into the default graph.
3. **Activate SHACL Regulatory Shapes:**
   - Navigate to **Import** → **Import RDF text snippet** (Turtle format), paste `queries/shacl-regulatory-gate.ttl`, and set **Target graph** to **Named graph:** `http://rdf4j.org/schema/rdf4j#SHACLShapeGraph`.
4. **Run Programmatic Batch ETL & REST Push:**
   ```bash
   export GRAPHDB_STATEMENTS_URL="http://localhost:7200/repositories/pharma-snomed-idmp/statements"
   python pipeline/build_and_validate_kg.py
   ```
5. **Execute Provenance & DDI Audit Queries:**
   - Open the **SPARQL** workspace and run `queries/sparql-star-provenance.rq` and `queries/sparql-polypharmacy-ddi-audit.rq`.

---

## 7. Architectural Decision Records (ADRs)

- **ADR-001 — Canonical OBO Foundry BFO 2020 Alignment & Disjointness:** Anchors domain classes to `obo:BFO_0000040` (`MaterialEntity`), `obo:BFO_0000016` (`Disposition`), and `obo:BFO_0000031` (`GenericallyDependentContinuant`) with `owl:AllDisjointClasses`, ensuring rigorous disjointness between physical molecules, clinical conditions, and administrative payer artifacts.
- **ADR-002 — Compositional OWL 2 RL Property Chains & Hybrid Open/Closed Governance:** Replaces brittle hard-coded rules with declarative `owl:propertyChainAxiom` definitions (`:hasActiveIngredient` $\circ$ `:targetsProtein` $\circ$ `:associatedWithDisease`) under the Open-World Assumption while enforcing strict Closed-World regex validation on `MPID`, `NDC`, and `NPI` codes via `SHACL`.
- **ADR-003 — Quarantine-First Python ETL & RDF-star Provenance:** Isolates malformed external CSV submissions (`data/quarantine_batch.ttl`) via `pySHACL` prior to triple-store ingestion and attaches `:confidenceScore` and `prov:wasDerivedFrom` metadata directly to quoted triples (`<< s p o >>`) without RDF 1.1 reification quad-explosion.
- **ADR-004 — Continuous Ontology Governance via GitHub Actions:** Enforces automated syntax parsing and SHACL regression gates on every commit before schema changes reach downstream clinical or GraphRAG consumers.
