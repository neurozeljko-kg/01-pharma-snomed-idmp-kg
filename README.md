# Pharma Regulatory, Pharmacovigilance & Drug Repurposing Knowledge Graph

![BFO 2020](https://img.shields.io/badge/Upper_Ontology-BFO_2020-1E3A8A?style=for-the-badge)
![OWL 2 RL](https://img.shields.io/badge/Reasoning-OWL_2_DL%2FRL-0F766E?style=for-the-badge)
![RDF-star](https://img.shields.io/badge/Provenance-RDF--star-7C3AED?style=for-the-badge)
![SHACL](https://img.shields.io/badge/Governance-SHACL_Closed--World_Gate-B91C1C?style=for-the-badge)
![GraphDB](https://img.shields.io/badge/Triple_Store-Ontotext_GraphDB_11.5-EA580C?style=for-the-badge)
![Standards](https://img.shields.io/badge/Standards-ISO_IDMP_%7C_SNOMED_CT_%7C_NDC%2FNPI-0369A1?style=for-the-badge)

Enterprise neuro-symbolic Knowledge Graph implementing **Basic Formal Ontology (BFO 2020)** upper-level alignment, **ISO IDMP** (`MPID`), **SNOMED CT**, US healthcare identifiers (`NDC`, `NPI`, `HIPAA`), automated **OWL 2 DL/EL/RL** reasoning, **RDF-star** statement-level provenance, and **SHACL** transactional regulatory gating.

---

## Neuro-Symbolic Architecture Pipeline

```mermaid
flowchart LR
    A[Protégé OWL 2<br/>BFO 2020 Schema] --> B[(GraphDB 11.5<br/>OWL2-RL Reasoner)]
    C[SHACL Regulatory Gate<br/>MPID & NDC Check] -->|Transactional Audit| B
    D[RDF-star Layer<br/>EMA & FDA Provenance] --> B
    B --> E[SPARQL-star<br/>Clinical & Payer Audit]
```

---

## Repository Structure

```text
01-pharma-snomed-idmp-kg/
├── README.md
├── ontology/
│   └── pharma-core.ttl
├── queries/
│   ├── sparql-star-provenance.rq
│   └── shacl-regulatory-gate.ttl
└── screenshots/
    └── 04-graphdb-visual-graph.png
```

---

## 1. BFO 2020 Upper-Ontology & Domain Schema Matrix

| BFO 2020 Category | Domain Class | Regulatory / Clinical Identifier | Representative Individual |
| :--- | :--- | :--- | :--- |
| `MaterialEntity` | `:MedicinalProduct` | ISO IDMP (`:hasMPID`), `:hasNDC` | `:Lipitor_20mg_Tablet`, `:Rinvoq_15mg_Tablet` |
| `MaterialEntity` | `:ChemicalEntity` | Active Pharmaceutical Ingredient | `:Atorvastatin_Molecule`, `:Upadacitinib_Molecule` |
| `MaterialEntity` | `:MetabolicEnzyme` | Hepatic CYP450 Pathway | `:CYP3A4` |
| `MaterialEntity` | `:TargetProtein` | Therapeutic Protein Target | `:JAK1_Kinase` |
| `MaterialEntity` | `:HealthcareProvider` | US Prescriber (`:hasNPI`) | `:Dr_Smith_Clinic` (`1234567893`) |
| `Disposition` | `:AutoimmuneDisease` | `:snomedCode` (`69896004`) | `:Rheumatoid_Arthritis` |
| `GenericallyDependentContinuant` | `:PriorAuthorizationRequest` | `:hipaaDeidentified` (`true`) | `:PA_Req_2026_001` |

---

## 2. Automated OWL 2 DL/EL/RL Reasoning Rules

| Defined Class | OWL 2 Logical Axiom Pattern | Classified Individual | Automated Decision |
| :--- | :--- | :--- | :--- |
| `:CYP3A4_HighRisk_Drug` | `hasActiveIngredient some (metabolizedBy value CYP3A4)` | `:Lipitor_20mg_Tablet` | Flag hepatic DDI risk |
| `:RepurposingCandidate_Drug` | `hasActiveIngredient some (targetsProtein some (associatedWithDisease value Rheumatoid_Arthritis))` | `:Rinvoq_15mg_Tablet` | Prioritize JAK1 repurposing |
| `:PriorAuth_AutoApproved_Request` | `forProduct some MedicinalProduct and forDiagnosis some Disease and prescribedBy some HealthcareProvider` | `:PA_Req_2026_001` | Auto-approve payer claim |

---

## 3. Visual Knowledge Graph (GraphDB Workbench)

![GraphDB Visual Graph](screenshots/04-graphdb-visual-graph.png)

---

## 4. SPARQL-star Provenance Query & Verified Output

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

### Verified Execution Result

| drug | mpid | ndc | molecule | enzyme | confidence | phase | source |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `:Lipitor_20mg_Tablet` | `"EU-10088-0002"` | `"0071-0156-23"` | `:Atorvastatin_Molecule` | `:CYP3A4` | `0.98` | `"Phase IV Pharmacovigilance"` | `"EMA/CHMP Assessment Report 2026"` |

---

## 5. SHACL Closed-World Regulatory Gate

```turtle
PREFIX : [http://neurozeljko.org/ontologies/pharma-snomed-idmp#](http://neurozeljko.org/ontologies/pharma-snomed-idmp#)
PREFIX sh: [http://www.w3.org/ns/shacl#](http://www.w3.org/ns/shacl#)
PREFIX xsd: [http://www.w3.org/2001/XMLSchema#](http://www.w3.org/2001/XMLSchema#)

:MedicinalProductRegulatoryShape a sh:NodeShape ;
    sh:targetClass :MedicinalProduct ;
    sh:property [
        sh:path :hasMPID ;
        sh:minCount 1 ;
        sh:datatype xsd:string ;
        sh:message "REGULATORY BLOCK: Missing mandatory ISO IDMP (hasMPID) code." ;
    ] ;
    sh:property [
        sh:path :hasNDC ;
        sh:minCount 1 ;
        sh:datatype xsd:string ;
        sh:message "REGULATORY BLOCK: Missing mandatory US National Drug Code (hasNDC)." ;
    ] .
```

---

## 6. Architectural Decision Records (ADRs)

- **ADR-001 (BFO 2020 Upper-Level Alignment):** Separates physical biochemical continuants (`MaterialEntity`) from clinical states (`Disposition`) and regulatory records (`GenericallyDependentContinuant`) to eliminate semantic drift across cross-border datasets.
- **ADR-002 (RDF-star Statement Provenance):** Replaces verbose RDF 1.1 blank-node reification with embedded triples (`<< s p o >>`) to bind `:confidenceScore`, `:clinicalPhase`, and `prov:wasDerivedFrom` metadata directly to pharmacological assertions.
- **ADR-003 (SHACL Closed-World Transactional Gate):** Enforces mandatory `:hasMPID` and `:hasNDC` string cardinality (`sh:minCount 1`) in GraphDB prior to commit, blocking incomplete regulatory payloads before inference occurs.
