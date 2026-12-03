"""Premier test de la base : le paquet s'importe et déclare sa version."""

import re

import mioevents
from mioevents import alerts, evaluation, ingestion, nlp, preprocessing, streaming


def test_version_est_declaree():
    assert re.fullmatch(r"\d+\.\d+\.\d+", mioevents.__version__)


def test_sous_paquets_importables():
    modules = (alerts, evaluation, ingestion, nlp, preprocessing, streaming)
    for module in modules:
        assert module.__name__.startswith("mioevents.")
