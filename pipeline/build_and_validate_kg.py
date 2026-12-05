import csv
import os
import sys
import urllib.request
from pathlib import Path
from rdflib import Graph, Literal, Namespace, URIRef
from rdflib.namespace import RDF, XSD
from pyshacl import validate

BASE_DIR = Path(__file__).resolve().parent.parent
NS = Namespace("http://neurozeljko.org/ontologies/pharma-snomed-idmp#")
PROV = Namespace("http://www.w3.org/ns/prov#")


def build_and_validate():
    ontology_graph = Graph()
    ontology_graph.parse(BASE_DIR / "ontology" / "pharma-core.ttl", format="turtle")

    shacl_graph = Graph()
    shacl_graph.parse(BASE_DIR / "queries" / "shacl-regulatory-gate.ttl", format="turtle")

    validated_graph = Graph()
    validated_graph.bind("", NS)
    validated_graph.bind("prov", PROV)

    quarantine_graph = Graph()
    quarantine_graph.bind("", NS)

    rdf_star_lines = []
    passed_count = 0
    quarantined_count = 0

    with open(BASE_DIR / "data" / "raw_pharma_batch.csv", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            candidate = Graph()
            candidate.bind("", NS)

            drug_uri = NS[row["drug_id"].strip()]
            ing_uri = NS[row["ingredient_id"].strip()]

            candidate.add((drug_uri, RDF.type, NS.MedicinalProduct))
            if row["mpid"].strip():
                candidate.add((drug_uri, NS.hasMPID, Literal(row["mpid"].strip(), datatype=XSD.string)))
            if row["ndc"].strip():
                candidate.add((drug_uri, NS.hasNDC, Literal(row["ndc"].strip(), datatype=XSD.string)))

            candidate.add((ing_uri, RDF.type, NS.ChemicalEntity))
            candidate.add((drug_uri, NS.hasActiveIngredient, ing_uri))

            if row["enzyme_id"].strip():
                enz_uri = NS[row["enzyme_id"].strip()]
                candidate.add((enz_uri, RDF.type, NS.MetabolicEnzyme))
                candidate.add((ing_uri, NS.metabolizedBy, enz_uri))
                rdf_star_lines.append(
                    f'<< :{row["ingredient_id"].strip()} :metabolizedBy :{row["enzyme_id"].strip()} >> '
                    f':confidenceScore "{row["confidence"].strip()}"^^xsd:decimal ; '
                    f':clinicalPhase "{row["phase"].strip()}" ; '
                    f'prov:wasDerivedFrom "{row["source"].strip()}" .'
                )

            if row["target_id"].strip():
                tgt_uri = NS[row["target_id"].strip()]
                candidate.add((tgt_uri, RDF.type, NS.TargetProtein))
                candidate.add((ing_uri, NS.targetsProtein, tgt_uri))

            conforms, _, report_text = validate(
                data_graph=candidate,
                shacl_graph=shacl_graph,
                ont_graph=ontology_graph,
                inference="rdfs",
                abort_on_first=False,
            )

            if conforms:
                for triple in candidate:
                    validated_graph.add(triple)
                passed_count += 1
                print(f"[PASS] {row['drug_id']} -> Admitted to validated KG")
            else:
                for triple in candidate:
                    quarantine_graph.add(triple)
                quarantined_count += 1
                print(f"[QUARANTINED] {row['drug_id']} -> Blocked by SHACL regulatory gate")

    out_validated = BASE_DIR / "data" / "validated_batch.ttl"
    out_quarantine = BASE_DIR / "data" / "quarantine_batch.ttl"

    validated_ttl = validated_graph.serialize(format="turtle")
    if rdf_star_lines:
        validated_ttl += "\n# RDF-star Epistemic Provenance Statements\n" + "\n".join(rdf_star_lines) + "\n"

    out_validated.write_text(validated_ttl, encoding="utf-8")
    quarantine_graph.serialize(destination=str(out_quarantine), format="turtle")

    print(f"\nSummary: {passed_count} records validated, {quarantined_count} records quarantined.")
    if passed_count == 0 or quarantined_count == 0:
        sys.exit(1)

    graphdb_endpoint = os.getenv("GRAPHDB_STATEMENTS_URL")
    if graphdb_endpoint:
        req = urllib.request.Request(
            graphdb_endpoint,
            data=validated_ttl.encode("utf-8"),
            headers={"Content-Type": "application/x-turtle"},
            method="POST",
        )
        with urllib.request.urlopen(req) as resp:
            print(f"GraphDB REST Push HTTP Status: {resp.status}")


if __name__ == "__main__":
    build_and_validate()
