from libs.prizes_configs import prize_processor


def make_prizes_data():
    return [{
        'prizeAmount': 100,
        'prizeAmountAdjusted': 200,
        'awardYear': '2001',
        'category': {'en': 'Physics'},
        'prizeStatus': 'received',
        'motivation': {'en': 'for a discovery'},
    }]


def test_full_prize_and_unchanged_input():
    prizes = make_prizes_data()
    expected = [{
        'prize_amount': 100,
        'prize_amount_adjusted': 200,
        'award_year': 2001,
        'category_en': 'Physics',
        'prize_status': 'received',
        'motivation_en': 'for a discovery',
    }]
    processor = prize_processor()
    result = processor(prizes)
    assert result == expected
    assert prizes == make_prizes_data()


def test_missing_fields():
    processor = prize_processor()
    expected = [{
        'prize_amount': None,
        'prize_amount_adjusted': None,
        'award_year': None,
        'category_en': None,
        'prize_status': None,
        'motivation_en': None,
    }]
    result = processor([{}])
    assert result == expected


def test_multiple_and_empty_prize_lists():
    processor = prize_processor()
    result = processor([{'awardYear': '1903'}, {'awardYear': '1911'}])
    assert [prize['award_year'] for prize in result] == [1903, 1911]
    assert processor([]) == []
    assert processor(None) == []
