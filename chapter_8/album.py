# Create a function that returns an album dictionary.
def make_album(artist_name, album_title, no_of_songs=None):
    """Return an album dictionary."""
    album = {"Title": album_title, "Artist": artist_name}
    if no_of_songs :
        album["No. of songs"] = no_of_songs
    return album

album = make_album("Michael Jackson", "Thriller", 9)
print(album)
album = make_album("Taylor Swift", "The Life of a Showgirl")
print(album)
album = make_album("Bad Bunny", "DeBÍ TiRAR MáS FOToS")
print(album)

# Using a while loop with a function.
print("Enter album title and artist name.")
print("Enter 'q' to exit.")

while True:
    title = input("Enter album title: ")
    if title == "q":
        break

    artist = input("Enter artist name: ")
    if artist == "q":
            break

    album = make_album(title, artist)
    print(album)