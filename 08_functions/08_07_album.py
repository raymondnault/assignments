'''

Raymond Nault
Chapter 8: Functions

'''

# function to create an album dictionary

def make_album(artist, title, tracks=None):
    album = {'artist': artist, 'title': title}
    if tracks:
        album['tracks'] = tracks
    return album

print(make_album('J Cole', 'The Fall Off', tracks=24))
print(make_album('Kendrick Lamar', 'Mr. Morale & the Big Steppers', tracks=18))
print(make_album('Jay-Z', 'The Black Album', tracks=10))