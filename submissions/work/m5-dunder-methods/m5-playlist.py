class Playlist:
    def __init__(self, name):
        self.name = name
        self.songs = []

    def add(self, song):
        self.songs.append(song)

    def __len__(self):
        return len(self.songs)

    def __getitem__(self, index):
        return self.songs[index]

    def __contains__(self, song):
        return song in self.songs

    def __iter__(self):
        return iter(self.songs)

    def __repr__(self):
        return f"Playlist('{self.name}', {len(self)} songs)"


p = Playlist("Chill")

for song in ["Kesariya", "Ilahi", "Kun Faya Kun"]:
    p.add(song)

print(p)
print(len(p), p[0], p[-1])
print(p[1:])
print("Ilahi" in p, "Believer" in p)

for song in p:
    print("-", song)
