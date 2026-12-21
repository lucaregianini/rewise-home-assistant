from custom_components.rewise.const import model_name


def test_model_shows_the_real_board():
    assert model_name("A3", "A3-0B19E4") == "Rewise Air A3"
    assert model_name(None, "A3-0B19E4") == "Rewise Air A3"
    assert model_name("A2", "A2-3B35D8") == "Rewise Air A2"
    assert model_name(None, "A2-3B35D8") == "Rewise Air A2"
