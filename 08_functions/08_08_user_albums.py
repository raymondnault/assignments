'''

Raymond Nault
Chapter 8: Functions

'''

# making a while loop using 8-7 album function

def make_album(artist, title, tracks=None):
    album = {'artist': artist, 'title': title}
    if tracks:
        album['tracks'] = tracks
    return album

print(make_album('J Cole', 'The Fall Off', tracks=24))
print(make_album('Kendrick Lamar', 'Mr. Morale & the Big Steppers', tracks=18))
print(make_album('Jay-Z', 'The Black Album', tracks=10))

while True:
    artist = input("Enter artist name (or 'q' to quit): ")
    if artist.lower() == 'q':
        quit("Exiting the program.")
    title = input("Enter album title: ")
    tracks = input("Enter number of tracks (or leave blank): ")
    tracks = int(tracks) if tracks else None
    album = make_album(artist, title, tracks)
    print(album)