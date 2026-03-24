from pandas import Series

#as a dictionary
s = Series(data = {
    'USA' : 28515,
    'Russia' : 5656,
    'China' : 54455,
    'South Korea' : 454545,
    'UK' : 989898,
    'France' : 54878,
    'Germany' : 45647,
    'Japan': 456789,
    'Canada' : 12346
}, name = 'gdp_countries')

print('\nGDP for countries:')
print(s)

#mask/condition
condition = s > 10000
assert isinstance(condition, Series)
print('\n', condition)
print('\n', s[condition]) #object of the class series

print('')
#complex condition
print('Countries with GDP between 2 and 20 trln USD:')
print(s[(s>2000) & (s < 20000)])

print('')

#using NOT in condition
print('Other countries: use ~ operator')
print(s[~((s > 2000) & (s < 20000))])

print('')

#select by numeric index: use iloc
print ('Select by numeric index')
print(s.iloc[1:3])

print('')


# as a list
gdp_regions = Series(data = [12345, 45654, 45456, 45454, 78787, 78987],
                     index = ['Asia', 'North America', 'Europe', 'South America', 'Africa', 'Oceania'],
                     name='gdp_regions')

print('\nGDP for regions1:')
print(gdp_regions)


#here we add two more values to the dictionary
gdp_regions['Arctica'] = 67
gdp_regions['Antarctica'] = 90

print('\nGDP for regions2:')
print(gdp_regions)

print('Value for Antarctida: ')
print(gdp_regions['Antarctica'])

print(gdp_regions[['Asia', 'North America', 'Europe']])

print('\n', gdp_regions.loc['Asia'])
print(gdp_regions.loc[['Asia', 'Europe']])


#use loc attribute to select subset of values
assert gdp_regions.loc[['Asia', 'North America', 'Europe']].equals(
    Series(index= ['Asia', 'North America', 'Europe'], data = [12345, 45654, 45456])
)

#assert key is in keys collection
assert 'North America' in gdp_regions.keys()

#assert values is in values collection
assert 45454 in gdp_regions.values



