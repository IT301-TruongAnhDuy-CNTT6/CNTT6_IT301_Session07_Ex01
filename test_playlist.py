from playlist import Playlist


def create_playlist(codes):
    playlist = Playlist()
    for code in codes:
        playlist.add_last(code)
    return playlist


def test_count_counts_all_nodes():
    playlist = create_playlist(["ZM001", "ZM002", "ZM003", "ZM004"])
    assert playlist.count() == 4


def test_count_empty_playlist():
    playlist = Playlist()
    assert playlist.count() == 0


def test_find_returns_position_without_changing_playlist():
    playlist = create_playlist(["ZM001", "ZM002", "ZM003", "ZM004"])
    original_head = playlist.head
    original_text = playlist.to_text()
    assert playlist.find("ZM003") == 2
    assert playlist.head is original_head
    assert playlist.to_text() == original_text


def test_find_missing_returns_none_without_changing_playlist():
    playlist = create_playlist(["ZM001", "ZM002", "ZM003", "ZM004"])
    original_head = playlist.head
    original_text = playlist.to_text()
    assert playlist.find("ZM999") is None
    assert playlist.head is original_head
    assert playlist.to_text() == original_text
