import json
import os

from fix_plugin_gcp.resources.base import GraphBuilder
from fix_plugin_gcp.resources.container import GcpContainerBackup


def test_gcp_container_backup(random_builder: GraphBuilder) -> None:
    with open(os.path.dirname(__file__) + "/files/gke_backup.json") as f:
        GcpContainerBackup.collect(raw=json.load(f), builder=random_builder)

    backups = random_builder.nodes(clazz=GcpContainerBackup)
    assert len(backups) == 4
    first = backups[0]
    assert (
        first.cluster
        == "projects/axial-theater-464303-n1/locations/us-central1-a/clusters/secure-demo-cluster"
    )
    assert first.state == "SUCCEEDED"
