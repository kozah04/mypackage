from mypackage import myModule

def test_top_n():
    """
    make sure top_n works as expected
    """

    assert myModule.top_n([8, 3, 2, 7, 4], 3) == [8, 7, 4], "Incorrect"
    assert myModule.top_n([8, 3, 2, 7, 4], 1) == [8], "Incorrect"