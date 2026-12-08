from libs.laureates_configs import (
    org_processor,
    person_processor,
    process_org,
    process_person,
    process_year,
)


def make_person_data():
    return {
        'id': '1',
        'knownName': {'en': 'Alice'},
        'gender': 'female',
        'birth': {
            'date': '1943-00-00',
            'place': {
                'country': {'en': 'Poland'},
                'countryNow': {'en': 'France'},
            },
        },
        'nobelPrizes': [],
    }


def make_organization_data():
    return {
        'id': '2',
        'orgName': {'en': 'Test Organization'},
        'founded': {
            'date': '1945-00-00',
            'place': {
                'country': {'en': 'USA'},
                'countryNow': {'en': 'Switzerland'},
            },
        },
        'nobelPrizes': [],
    }


def test_year_conversion():
    cases = [
        ('1943-11-07', 1943),
        ('1943-00-00', 1943),
        ('1943', 1943),
        ('0000-00-00', None),
        ('', None),
        (None, None),
    ]

    for value, expected in cases:
        assert process_year(value) == expected


def test_person_fields():
    expected = {
        'id': 1,
        'name': 'Alice',
        'gender': 'female',
        'birth_year': 1943,
        'country_birth': 'Poland',
        'country_now': 'France',
        'prizes_relevant': [],
    }

    for processor in (process_person, person_processor()):
        person = make_person_data()

        assert processor(person) == expected
        assert person == make_person_data()


def test_organization_fields():
    expected = {
        'id': 2,
        'name': 'Test Organization',
        'founded_year': 1945,
        'country_founded': 'USA',
        'country_now': 'Switzerland',
        'prizes_relevant': [],
    }

    for processor in (process_org, org_processor()):
        organization = make_organization_data()

        assert processor(organization) == expected
        assert organization == make_organization_data()


def test_missing_fields():
    for processor in (process_person, process_org):
        result = processor({})

        assert result
        for value in result.values():
            assert value is None


def test_nested_prize_processing():
    raw = {'nobelPrizes': [{
        'awardYear': '2001',
        'category': {'en': 'Peace'},
        'prizeStatus': 'received',
    }]}
    expected = [{
        'prize_amount': None,
        'prize_amount_adjusted': None,
        'award_year': 2001,
        'category_en': 'Peace',
        'prize_status': 'received',
        'motivation_en': None,
    }]

    for processor in (process_person, process_org):
        result = processor(raw)
        assert result['prizes_relevant'] == expected
