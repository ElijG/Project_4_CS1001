import hw3
from data import CountyDemographics


def parse_operation(line: str):
    if line.strip() == "":
        return None

    parts = line.split(":")
    name = parts[0].strip()

    if name == "display" or name == "population-total":
        if len(parts) != 1:
            raise ValueError("invalid")
        return name, "", None

    if name == "filter-state":
        if len(parts) != 2:
            raise ValueError("needs one state")

        state = parts[1].strip()
        if state == "":
            raise ValueError("no abbreviation")

        return name, state, None

    if name == "population" or name == "percent":
        if len(parts) != 2:
            raise ValueError("needs one field")

    elif name == "filter-gt" or name == "filter-lt":
        if len(parts) != 3:
            raise ValueError("needs a field and a number")

    else:
        raise ValueError("invalid")

    field = parts[1].strip()
    if field not in FIELDS:
        raise ValueError("invalid")

    if name == "filter-gt" or name == "filter-lt":
        try:
            number = float(parts[2].strip())
        except ValueError:
            raise ValueError("number not valid")

        return name, field, number

    return name, field, None

def run_operation(current: list[CountyDemographics], name: str,argument: str, number: float | None):

    if name == "display":
        for county in current:
            print(county.county, county.state)
            print("Age:", county.age)
            print("Education:", county.education)
            print("Ethnicities:", county.ethnicities)
            print("Income:", county.income)
            print("Population:", county.population)
        return current

    if name == "filter-state":
        current = hw3.filter_by_state(current, argument)
        print("Filter state is {current}{argument}")
        return current

def apply_operation(counties: list[CountyDemographics], name: str, argument: str, threshold: float | None) -> list[CountyDemographics]:
    if name == 'display':
        for county in counties:
            print(f'{county.county}, {county.state}')
            print('Age:', county.age)
            print('Education:', county.education)
            print('Ethnicities:', county.ethnicities)
            print('Income:', county.income)
            print('Population:', county.population)
        return counties
    if name == 'population-total':
        print(f'2014 population: {hw3.population_total(counties)}')
        return counties
    if name == 'filter-state':
        filtered = hw3.filter_by_state(counties, argument)
        print(f'Filter: state == {argument} ({len(filtered)} entries)')
        return filtered

    category, key = argument.split('.', 1)
    if threshold is not None:
        if name == 'filter-gt':
            comparison = 'gt'
            if category == 'Education':
                filtered = hw3.education_greater_than(counties, key, threshold)
            elif category == 'Ethnicities':
                filtered = hw3.ethnicity_greater_than(counties, key, threshold)
            else:
                filtered = hw3.below_poverty_level_greater_than(counties, threshold)
        else:
            comparison = 'lt'
            if category == 'Education':
                filtered = hw3.education_less_than(counties, key, threshold)
            elif category == 'Ethnicities':
                filtered = hw3.ethnicity_less_than(counties, key, threshold)
            else:
                filtered = hw3.below_poverty_level_less_than(counties, threshold)
        print(f'Filter: {argument} {comparison} {threshold} ({len(filtered)} entries)')
        return filtered

    if name == 'population':
        if category == 'Education':
            result = hw3.population_by_education(counties, key)
        elif category == 'Ethnicities':
            result = hw3.population_by_ethnicity(counties, key)
        else:
            result = hw3.population_below_poverty_level(counties)
        print(f'2014 {argument} population: {result}')
    elif name == 'percent':
        if hw3.population_total(counties) == 0:
            raise ValueError('percentage is undefined because total population is zero')
        if category == 'Education':
            result = hw3.percent_by_education(counties, key)
        elif category == 'Ethnicities':
            result = hw3.percent_by_ethnicity(counties, key)
        else:
            result = hw3.percent_below_poverty_level(counties)
        print(f'2014 {argument} percentage: {result}')
    return counties


def main() -> None:
    if len(sys.argv) != 2:
        print('Error: expected one operations file. Usage: python hw4.py <operations-file>')
        raise SystemExit(1)

    path = sys.argv[1]
    try:
        with open(path, encoding='utf-8-sig') as operations_file:
            lines = operations_file.readlines()
    except (OSError, UnicodeError) as error:
        print(f'Error: could not read {path!r}: {error}')
        raise SystemExit(1)

    counties = build_data.get_data()
    print(f'Initial number of entries: {len(counties)}')
    for line_number, line in enumerate(lines, 1):
        try:
            operation = parse_operation(line)
            if operation is not None:
                name, argument, threshold = operation
                counties = apply_operation(counties, name, argument, threshold)
        except ValueError as error:
            print(f'Error on line {line_number}: {error}')


if __name__ == '__main__':
    main()
