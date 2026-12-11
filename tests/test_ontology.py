"""The pack ontology rolls up to catalog-declared classes (R008.1).

The engine's pack import flags every declared class whose ``rdfs:subClassOf``
chain never reaches a class the core catalog declares. The parents below are
the catalog-declared IRIs the deployed engine and main both declare;
``core#Device`` is the undeclared IRI that once orphaned ``FrigateCamera``.
"""

from __future__ import annotations

from pathlib import Path

import pytest
from rdflib import Graph, URIRef
from rdflib.namespace import Namespace, RDF, RDFS

OWL = Namespace("http://www.w3.org/2002/07/owl#")

pytestmark = pytest.mark.spec("CONN-FRIGATE-MCP-R008.1")

ONTOLOGY = (
    Path(__file__).resolve().parent.parent
    / "frigate_mcp"
    / "ontology"
    / "frigate.ttl"
)

CAMERA = "https://knuckles-team.github.io/ontology/connector/frigate#FrigateCamera"
CONFIGURATION_ITEM = "https://knuckles-team.github.io/ontology/core#ConfigurationItem"
DEVICE = "https://knuckles-team.github.io/ontology/infrastructure#Device"
UNDECLARED_DEVICE = "https://knuckles-team.github.io/ontology/core#Device"
CORE = "https://knuckles-team.github.io/ontology/core#"

#: The catalog-declared parents the rollup chain must terminate at.
DECLARED = {
    CONFIGURATION_ITEM,
    DEVICE,
    CORE + "Event",
    CORE + "Observation",
    CORE + "Recording",
}


def test_every_class_rolls_up_to_a_declared_catalog_class() -> None:
    graph = Graph()
    graph.parse(data=ONTOLOGY.read_text(encoding="utf-8"), format="turtle")
    classes = {str(s) for s in graph.subjects(RDF.type, OWL.Class)}
    assert classes, "the packaged ontology declares no classes"

    supers: dict[str, set[str]] = {}
    for sub, sup in graph.subject_objects(RDFS.subClassOf):
        if isinstance(sub, URIRef) and isinstance(sup, URIRef):
            supers.setdefault(str(sub), set()).add(str(sup))

    def rolls_up(cls: str) -> bool:
        seen: set[str] = set()
        frontier = [cls]
        while frontier:
            nxt = frontier.pop()
            if nxt in DECLARED:
                return True
            if nxt not in seen:
                seen.add(nxt)
                frontier.extend(supers.get(nxt, ()))
        return False

    def reaches_core(cls: str) -> bool:
        seen: set[str] = set()
        frontier = [cls]
        while frontier:
            nxt = frontier.pop()
            if nxt.startswith(CORE):
                return True
            if nxt not in seen:
                seen.add(nxt)
                frontier.extend(supers.get(nxt, ()))
        return False

    # The engine's orphan rule: every declared class links through a
    # catalog-declared ancestor.
    assert sorted(c for c in classes if not rolls_up(c)) == []
    # The SDK conformance roll-up rule: every class outside the core
    # namespace reaches it through its parent chain.
    assert sorted(c for c in classes if not c.startswith(CORE)
                  and not reaches_core(c)) == []
    # The camera class carries the fleet's dual parent, and no declared
    # parent is the undeclared core#Device.
    assert supers[CAMERA] == {CONFIGURATION_ITEM, DEVICE}
    parents = {parent for chain in supers.values() for parent in chain}
    assert UNDECLARED_DEVICE not in parents