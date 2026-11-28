bird_counts = {'kea':42, 'weka':14, 'kiwi':56}
bird_counts.get('kea')
print(bird_counts.get('kea'))
print(bird_counts.get('kereru', 99))

print(bird_counts.keys())
print(bird_counts.items())