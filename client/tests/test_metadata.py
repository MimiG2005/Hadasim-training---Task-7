from client.src.storage.metadata import MetadataManager

def test_metadata_add_and_save(tmp_path):
    meta_file = tmp_path / "metadata.json"

    metadata = MetadataManager(meta_file)
    metadata.load()

    metadata.add({
        "hash": "123",
        "filename": "test.txt",
        "uploaded_at": "2026-01-07T10:00:00"
    })
    metadata.save()

    # טוענים מחדש מהדיסק
    metadata2 = MetadataManager(meta_file)
    metadata2.load()

    assert len(metadata2.list_all()) == 1
    assert metadata2.list_all()[0]["filename"] == "test.txt"
