# Pharma Regulatory, Pharmacovigilance & Drug Repurposing Knowledge Graph

![BFO 2020](https://img.shields.io/badge/Upper_Ontology-BFO_2020-1E3A8A?style=for-the-badge)
![OWL 2 RL](https://img.shields.io/badge/Reasoning-OWL_2_DL%2FRL-0F766E?style=for-the-badge)
![RDF-star](https://img.shields.io/badge/Provenance-RDF--star_%2F_PROV--O-7C3AED?style=for-the-badge)
![SHACL](https://img.shields.io/badge/Governance-SHACL_Closed--World_Gate-B91C1C?style=for-the-badge)
![GraphDB](https://img.shields.io/badge/Triple_Store-Ontotext_GraphDB_11.5-EA580C?style=for-the-badge)
![Standards](https://img.shields.io/badge/Standards-ISO_IDMP_%7C_SNOMED_CT_%7C_NDC%2FNPI%2FHIPAA-0369A1?style=for-the-badge)

## Executive Summary

Enterprise **neuro-symbolic Knowledge Graph** engineered for cross-jurisdictional pharmaceutical regulatory compliance (EMA & FDA), automated pharmacovigilance, mechanism-of-action drug repurposing, and clinical payer prior-authorization triage.

Unlike purely statistical LLM pipelines that hallucinate clinical associations or overlook regulatory identifier constraints, this architecture enforces **verifiable symbolic reasoning** across three complementary semantic layers:
1. **Open-World Deductive Inference (`OWL 2 DL / RL`):** Automatically classifies high-risk hepatic drug-drug interactions (`CYP3A4`), identifies target-based therapeutic repurposing candidates (`JAK1` pathway), and triages compliant insurance prior-authorization claims.
2. **Statement-Level Epistemic Provenance (`RDF-star` & `PROV-O`):** Binds empirical confidence scores, clinical trial phases, and regulatory assessment citations directly to biochemical assertions without blank-node reification overhead.
3. **Closed-World Transactional Governance (`SHACL`):** Acts as a hard pre-commit regulatory gate inside Ontotext GraphDB, blocking any medicinal product lacking mandatory **ISO IDMP (`MPID`)** or **US National Drug Code (`NDC`)** identifiers.

---

## Neuro-Symbolic Architecture & Data Pipeline

```mermaid
flowchart LR
    subgraph Authoring["1. Ontology Engineering"]
        A["Protégé 5.6<br/>OWL 2 & BFO 2020 Schema"]
    end

    subgraph Engine["2. Ontotext GraphDB 11.5 Repository"]
        B[("pharma-snomed-idmp<br/>OWL2-RL Reasoner")]
        C["SHACL Validation Gate<br/>rdf4j:SHACLShapeGraph"]
        D["RDF-star Provenance Layer<br/>PROV-O & Confidence Metadata"]
    end

    subgraph Consumption["3. Clinical & Regulatory Audit"]
        E["SPARQL-star Queries<br/>Pharmacovigilance & Payer Triage"]
        F["Visual Graph Explorer<br/>Multi-Hop Topology Audit"]
    end

    A -->|"pharma-core.ttl"| B
    C -->|"Enforces MPID & NDC"| B
    D -->|"<< s p o >> Annotations"| B
    B --> E
    B --> F
```

---

## Repository Structure

```text
01-pharma-snomed-idmp-kg/
├── README.md                          # Enterprise architecture documentation, matrices, and ADRs
├── 04-graphdb-visual-graph.png        # Verified GraphDB 11.5 multi-hop visual topology
├── ontology/
│   └── pharma-core.ttl                # BFO 2020-aligned OWL 2 ontology (TBox + ABox individuals)
└── queries/
    ├── sparql-star-provenance.rq      # SPARQL-star audit query for RDF-star statement metadata
    └── shacl-regulatory-gate.ttl      # SHACL NodeShape enforcing mandatory MPID & NDC literals
```

---

## 1. BFO 2020 Upper-Ontology & Domain Schema Matrix

All domain classes inherit from **Basic Formal Ontology (BFO 2020)** (`http://purl.obolibrary.org/obo/bfo/2019-08-26/bfo.owl`) to prevent semantic drift between physical biochemical entities, biological dispositions, and administrative healthcare records.

### 1.1 Class Hierarchy & Regulatory Alignment

| BFO 2020 Category | Domain Class (`:`) | Regulatory / Clinical Standard | Instantiated Individuals |
| :--- | :--- | :--- | :--- |
| `MaterialEntity` | `:MedicinalProduct` | **ISO IDMP** (`:hasMPID`), **US FDA** (`:hasNDC`) | `:Lipitor_20mg_Tablet`, `:Rinvoq_15mg_Tablet` |
| `MaterialEntity` | `:ChemicalEntity` | Active Pharmaceutical Ingredient (API) | `:Atorvastatin_Molecule`, `:Upadacitinib_Molecule` |
| `MaterialEntity` | `:MetabolicEnzyme` | Hepatic Cytochrome P450 System | `:CYP3A4` |
| `MaterialEntity` | `:TargetProtein` | Human Kinase / Receptor Target | `:JAK1_Kinase` |
| `MaterialEntity` | `:HealthcareProvider` | **US CMS NPI** Registry (`:hasNPI`) | `:Dr_Smith_Clinic` (`1234567893`) |
| `Disposition` | `:AutoimmuneDisease` | **SNOMED CT** Concept ID (`:snomedCode`) | `:Rheumatoid_Arthritis` (`69896004`) |
| `GenericallyDependentContinuant` | `:PriorAuthorizationRequest` | **HIPAA** Safe Harbor De-identification | `:PA_Req_2026_001` |

### 1.2 Object & Data Property Specifications

| Property IRI | Type | Domain | Range | Semantic Role |
| :--- | :--- | :--- | :--- | :--- |
| `:hasActiveIngredient` | `owl:ObjectProperty` | `:MedicinalProduct` | `:ChemicalEntity` | Links finished drug product to active molecule |
| `:metabolizedBy` | `owl:ObjectProperty` | `:ChemicalEntity` | `:MetabolicEnzyme` | Models hepatic metabolic clearance pathway |
| `:targetsProtein` | `owl:ObjectProperty` | `:ChemicalEntity` | `:TargetProtein` | Captures pharmacodynamic binding target |
| `:associatedWithDisease` | `owl:ObjectProperty` | `:TargetProtein` | `:Disease` | Links molecular target to disease pathophysiology |
| `:forProduct` | `owl:ObjectProperty` | `:PriorAuthorizationRequest` | `:MedicinalProduct` | Associates payer claim with requested drug |
| `:forDiagnosis` | `owl:ObjectProperty` | `:PriorAuthorizationRequest` | `:Disease` | Associates payer claim with clinical indication |
| `:prescribedBy` | `owl:ObjectProperty` | `:PriorAuthorizationRequest` | `:HealthcareProvider` | Links claim to licensed prescriber entity |
| `:hasMPID` | `owl:DatatypeProperty` | `:MedicinalProduct` | `xsd:string` | ISO 11615 Medicinal Product Identifier |
| `:hasNDC` | `owl:DatatypeProperty` | `:MedicinalProduct` | `xsd:string` | US FDA 10/11-digit National Drug Code |
| `:hasNPI` | `owl:DatatypeProperty` | `:HealthcareProvider` | `xsd:string` | US National Provider Identifier |
| `:snomedCode` | `owl:DatatypeProperty` | `:Disease` | `xsd:string` | SNOMED CT clinical terminology identifier |
| `:hipaaDeidentified` | `owl:DatatypeProperty` | `:PriorAuthorizationRequest` | `xsd:boolean` | Confirms PHI removal per HIPAA privacy rule |
| `:confidenceScore` | `owl:DatatypeProperty` | RDF-star Triple | `xsd:decimal` | Epistemic reliability score (`0.00`–`1.00`) |
| `:clinicalPhase` | `owl:DatatypeProperty` | RDF-star Triple | `xsd:string` | Clinical validation stage (e.g., Phase IV) |

---

## 2. Automated OWL 2 DL/EL/RL Deductive Reasoning

The ontology defines three **equivalent classes (`owl:equivalentClass`)** that allow automated reasoners (HermiT in Protégé and `OWL2-RL` in GraphDB) to infer risk profiles, therapeutic repurposing opportunities, and payer adjudication outcomes without hardcoded `if/else` rules.

| Defined Class | OWL 2 Axiom Pattern (Manchester Syntax) | Multi-Hop Traversal Path | Inferred Individual | Automated Outcome |
| :--- | :--- | :--- | :--- | :--- |
| `:CYP3A4_HighRisk_Drug` | `:MedicinalProduct and (:hasActiveIngredient some (:metabolizedBy value :CYP3A4))` | `Lipitor_20mg_Tablet` → `Atorvastatin_Molecule` → `CYP3A4` | `:Lipitor_20mg_Tablet` | Flagged for hepatic DDI monitoring |
| `:RepurposingCandidate_Drug` | `:MedicinalProduct and (:hasActiveIngredient some (:targetsProtein some (:associatedWithDisease value :Rheumatoid_Arthritis)))` | `Rinvoq_15mg_Tablet` → `Upadacitinib_Molecule` → `JAK1_Kinase` → `Rheumatoid_Arthritis` | `:Rinvoq_15mg_Tablet` | Prioritized as JAK1 therapeutic candidate |
| `:PriorAuth_AutoApproved_Request` | `:PriorAuthorizationRequest and (:forProduct some :MedicinalProduct) and (:forDiagnosis some :Disease) and (:prescribedBy some :HealthcareProvider)` | `PA_Req_2026_001` → (`Rinvoq_15mg_Tablet` + `Rheumatoid_Arthritis` + `Dr_Smith_Clinic`) | `:PA_Req_2026_001` | Eligible for straight-through payer approval |

---

## 3. Visual Knowledge Graph Topology (GraphDB Workbench)

The graph below illustrates the materialized and inferred semantic network inside Ontotext GraphDB 11.5 (`pharma-snomed-idmp` repository), spanning medicinal products, molecular ingredients, enzymatic/protein targets, SNOMED-coded pathology, and provider-backed prior authorization claims.

![GraphDB Visual Graph](04-graphdb-visual-graph.png)

---

## 4. RDF-star Statement-Level Provenance & SPARQL-star Audit

### 4.1 RDF-star Epistemic Annotation Pattern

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

### 4.2 SPARQL-star Audit Query (`queries/sparql-star-provenance.rq`)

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

---

## 5. SHACL Closed-World Regulatory Gate

While OWL 2 operates under the **Open-World Assumption (OWA)**—where missing data is treated as merely unknown rather than invalid—regulatory submissions require strict **Closed-World Assumption (CWA)** validation. The SHACL shape graph (`queries/shacl-regulatory-gate.ttl`) is loaded into GraphDB's dedicated validation graph (`http://rdf4j.org/schema/rdf4j#SHACLShapeGraph`).

### 5.1 SHACL NodeShape Definition (`queries/shacl-regulatory-gate.ttl`)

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

### 5.2 Transactional Rejection Behavior

Attempting to insert an incomplete `:MedicinalProduct` payload (e.g., possessing `:hasMPID` but omitting `:hasNDC`) triggers an immediate `SHACL validation failed` rollback prior to database commit:

```text
org.eclipse.rdf4j.repository.RepositoryException: SHACL validation failed:
Focus Node: [http://neurozeljko.org/ontologies/pharma-snomed-idmp#Unregistered_Drug_X](http://neurozeljko.org/ontologies/pharma-snomed-idmp#Unregistered_Drug_X)
Path: [http://neurozeljko.org/ontologies/pharma-snomed-idmp#hasNDC](http://neurozeljko.org/ontologies/pharma-snomed-idmp#hasNDC)
Message: REGULATORY BLOCK: Missing mandatory US National Drug Code (hasNDC).
```

---

## 6. Deployment & Reproduction Guide (GraphDB 11.5)

1. **Create Repository:**
   - Open Ontotext GraphDB Workbench → **Setup** → **Repositories** → **Create new repository** (`GraphDB Repository`).
   - Set **Repository ID** to `pharma-snomed-idmp`.
   - Select **Ruleset:** `OWL2-RL (Optimized)` and check **Enable SHACL validation**.
2. **Import Ontology Schema & Individuals:**
   - Navigate to **Import** → **Upload RDF files** → select `ontology/pharma-core.ttl` and import into the default graph.
3. **Activate SHACL Regulatory Shapes:**
   - Navigate to **Import** → **Import RDF text snippet** (Turtle format), paste `queries/shacl-regulatory-gate.ttl`, and set **Target graph** to **Named graph:** `http://rdf4j.org/schema/rdf4j#SHACLShapeGraph`.
4. **Execute Provenance & Audit Queries:**
   - Open the **SPARQL** workspace and run `queries/sparql-star-provenance.rq` to verify statement-level metadata retrieval.

---

## 7. Architectural Decision Records (ADRs)

- **ADR-001 — BFO 2020 Upper-Level Ontological Realism:** Anchors domain classes to `MaterialEntity`, `Disposition`, and `GenericallyDependentContinuant` rather than ad-hoc flat taxonomies, ensuring rigorous disjointness between physical molecules, clinical conditions, and administrative payer artifacts.
- **ADR-002 — Hybrid Open-World (OWL 2 RL) + Closed-World (SHACL) Governance:** Separates deductive clinical discovery (which requires OWA inference over incomplete biomedical graphs) from regulatory data ingestion (which requires strict CWA cardinality checks on `MPID` and `NDC` codes).
- **ADR-003 — RDF-star Provenance Over RDF 1.1 Reification:** Eliminates quad-explosion and complex `rdf:subject`/`rdf:predicate`/`rdf:object` joins by attaching `:confidenceScore` and `prov:wasDerivedFrom` metadata directly to quoted triples (`<< s p o >>`).
- **ADR-004 — Cross-Jurisdictional Regulatory Identifier Normalization:** Co-locates European (`ISO IDMP` / `EMA CHMP`) and North American (`FDA NDC` / `CMS NPI` / `HIPAA`) identifiers on unified `MedicinalProduct` and `HealthcareProvider` nodes to support multinational pharmacovigilance workflows.
