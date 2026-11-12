from cvia.application.capabilities import ListImportCapabilities
from cvia.domain.sources import CapabilityStatus, SourceKind


def test_all_sources_are_explicit_and_not_falsely_advertised_as_ready() -> None:
    values = ListImportCapabilities().execute()
    assert {item.kind for item in values} == set(SourceKind)
    assert all(item.status is CapabilityStatus.PLANNED for item in values)
    assert all(item.sprint == 1 for item in values)


def test_linkedin_url_does_not_promise_automated_extraction() -> None:
    items = ListImportCapabilities().execute()
    linkedin = next(item for item in items if item.kind is SourceKind.LINKEDIN_URL)
    assert "no implica extracción automática" in linkedin.description
