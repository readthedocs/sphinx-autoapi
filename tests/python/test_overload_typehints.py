def test_overloads_hide_typehints_when_configured(builder, parse):
    builder("py3example", confoverrides={"autodoc_typehints": "none"})
    example_file = parse("_build/html/autoapi/example/index.html")

    for obj_id in (
        "example.overloaded_func",
        "example.A.overloaded_method",
        "example.A.overloaded_class_method",
    ):
        first = example_file.find(id=obj_id)
        signatures = first.find_parent("dl").find_all("dt", recursive=False)
        assert len(signatures) == 2
        assert [sig.find(class_="sig-param").text for sig in signatures] == ["a", "a"]
        assert all(not sig.find(class_="sig-return-typehint") for sig in signatures)
