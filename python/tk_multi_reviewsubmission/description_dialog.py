# Copyright (c) 2026 Shotgun Software Inc.
#
# CONFIDENTIAL AND PROPRIETARY
#
# This work is provided "AS IS" and subject to the Shotgun Pipeline Toolkit
# Source Code License included in this distribution package. See LICENSE.
# By accessing, using, copying or modifying this work you indicate your
# agreement to the Shotgun Pipeline Toolkit Source Code License. All rights
# not expressly granted therein are reserved by Shotgun Software Inc.

from typing import Optional, Tuple

import sgtk
from sgtk.platform.qt import QtGui


class DescriptionWidget(QtGui.QWidget):
    """
    Widget asking the user for the description of the Version to submit.
    """

    def __init__(self, parent: Optional[QtGui.QWidget] = None) -> None:
        """
        :param parent: Parent widget.
        """
        super().__init__(parent)

        # Picked up by the Toolkit dialog hosting this widget when it closes.
        self.exit_code = QtGui.QDialog.Rejected

        label = QtGui.QLabel("Description for the new Version (optional):")

        self._description_edit = QtGui.QPlainTextEdit()
        self._description_edit.setTabChangesFocus(True)

        submit_button = QtGui.QPushButton("Submit")
        submit_button.setDefault(True)
        submit_button.clicked.connect(self._on_submit)

        cancel_button = QtGui.QPushButton("Cancel")
        cancel_button.clicked.connect(self._on_cancel)

        buttons_layout = QtGui.QHBoxLayout()
        buttons_layout.addStretch()
        buttons_layout.addWidget(cancel_button)
        buttons_layout.addWidget(submit_button)

        layout = QtGui.QVBoxLayout(self)
        layout.addWidget(label)
        layout.addWidget(self._description_edit)
        layout.addLayout(buttons_layout)

        self.setMinimumSize(400, 200)
        self._description_edit.setFocus()

    @property
    def description(self) -> str:
        """
        Description entered by the user, stripped of surrounding whitespace.
        """
        return self._description_edit.toPlainText().strip()

    def _on_cancel(self) -> None:
        """
        Closes the dialog without submitting.
        """
        self.exit_code = QtGui.QDialog.Rejected
        self.close()

    def _on_submit(self) -> None:
        """
        Closes the dialog and confirms the submission.
        """
        self.exit_code = QtGui.QDialog.Accepted
        self.close()


def ask_for_description() -> Tuple[bool, Optional[str]]:
    """
    Shows a modal dialog asking the user for the description of the Version.

    :returns: A tuple telling whether the user confirmed the submission and the
        description entered, ``None`` when empty.
    """
    app = sgtk.platform.current_bundle()
    title = app.get_setting("display_name") or "Send for Review"

    result = app.engine.show_modal(title, app, DescriptionWidget)
    if not result:
        # The engine has no UI, submit without a description.
        return True, None

    status, widget = result
    if status != QtGui.QDialog.Accepted:
        return False, None

    return True, widget.description or None
