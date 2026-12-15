# Copyright (c) 2020 Shotgun Software Inc.
#
# CONFIDENTIAL AND PROPRIETARY
#
# This work is provided "AS IS" and subject to the Shotgun Pipeline Toolkit
# Source Code License included in this distribution package. See LICENSE.
# By accessing, using, copying or modifying this work you indicate your
# agreement to the Shotgun Pipeline Toolkit Source Code License. All rights
# not expressly granted therein are reserved by Shotgun Software Inc.


import sgtk

HookBaseClass = sgtk.get_hook_baseclass()


class SubmitterCreate(HookBaseClass):
    """
    Deprecated hook kept for backward compatibility with configurations still
    setting ``submitter_hook: '{self}/submitter_create.py'``.

    Create is no longer supported, so this hook forwards every call to the
    ``submitter_sgtk.py`` hook, which submits the Version to Flow Production
    Tracking directly. It will be removed in a future release, update your
    configuration to use ``{self}/submitter_sgtk.py`` instead.
    """

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.logger.warning(
            "The submitter_create.py hook is deprecated since Create is no longer "
            "supported. Versions are submitted with submitter_sgtk.py instead. "
            "Update the submitter_hook setting of tk-multi-reviewsubmission in "
            "your configuration to '{self}/submitter_sgtk.py'."
        )

        self.__submitter = self.parent.create_hook_instance("{self}/submitter_sgtk.py")

    def can_submit(self):
        """
        Checks if it's possible to submit versions given the current context/environment.

        :returns:               Flag telling if the hook can submit a version.
        :rtype:                 bool
        """
        return self.__submitter.can_submit()

    def submit_version(
        self,
        path_to_frames,
        path_to_movie,
        thumbnail_path,
        sg_publishes,
        sg_task,
        description,
        first_frame,
        last_frame,
    ):
        """
        Create a version in Flow Production Tracking for a given path and linked
        to the specified publishes.

        :param str path_to_frames: Path to the frames.
        :param str path_to_movie: Path to the movie.
        :param str thumbnail_path: Path to the thumbnail representing the version.
        :param list(dict) sg_publishes: Published files that have to be linked to the version.
        :param dict sg_task: Task that have to be linked to the version.
        :param str description: Description of the version.
        :param int first_frame: Version first frame.
        :param int last_frame: Version last frame.

        :returns:               The Version Shotgun entity dictionary that was created.
        :rtype:                 dict
        """
        return self.__submitter.submit_version(
            path_to_frames=path_to_frames,
            path_to_movie=path_to_movie,
            thumbnail_path=thumbnail_path,
            sg_publishes=sg_publishes,
            sg_task=sg_task,
            description=description,
            first_frame=first_frame,
            last_frame=last_frame,
        )
