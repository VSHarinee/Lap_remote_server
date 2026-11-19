from windows.media_api import MediaAPI


class MediaController:

    def __init__(self):
        self.media_api = MediaAPI()

    def volume_up(self):
        """
        Increase system volume.
        """
        self.media_api.volume_up()

    def volume_down(self):
        """
        Decrease system volume.
        """
        self.media_api.volume_down()

    def mute(self):
        """
        Toggle system mute.
        """
        self.media_api.mute()

    def play_pause(self):
        """
        Play or pause media.
        """
        self.media_api.play_pause()

    def next_track(self):
        """
        Skip to the next track.
        """
        self.media_api.next_track()

    def previous_track(self):
        """
        Go to the previous track.
        """
        self.media_api.previous_track()