import datetime
import sys
import sqlite3
from PyQt6.QtWidgets import QApplication, QWidget, QPushButton, QVBoxLayout, QLineEdit, QTableWidget, QTableWidgetItem, \
    QLabel
from PyQt6.QtCore import Qt
class notesApp(QWidget):
    def __init__(self):
        super().__init__()
        self.sql = sqlite3.connect('notes.db')
        self.conn = self.sql.cursor()
        self.conn.execute("CREATE TABLE IF NOT EXISTS NotesTable(Notes TEXT,date_added DATETIME DEFAULT CURRENT_TIMESTAMP)")
        self.sql.commit()
        self.button = QPushButton("add note",self)
        self.line = QLineEdit(self)
        self.line.setPlaceholderText("Type In The Note to either add or update it")
        self.button.setObjectName("button")
        self.button.clicked.connect(self.add_note)
        self.button2 = QPushButton("Show Notes",self)
        self.button2.clicked.connect(self.show_notes)
        self.button2.setObjectName("button2")
        self.table = QTableWidget(self)
        self.table.setColumnCount(3)
        self.table.setHorizontalHeaderLabels(["ID","Note", "Date"])
        self.table.horizontalHeader().setStretchLastSection(True)
        self.table.setWordWrap(True)
        self.label = QLabel("Please Type In Your Note",self)
        self.line2 = QLineEdit(self)
        self.line2.setPlaceholderText("The ID of the Note That You want to Delete or change")
        self.button3 = QPushButton("Delete Note",self)
        self.button3.setObjectName("button3")
        self.button3.clicked.connect(self.delete_note)
        self.button4 = QPushButton("Update Notes",self)
        self.button4.setObjectName("button4")
        self.button4.clicked.connect(self.update_note)
        self.initUI()
        self.show_notes()
        self.styleSheet()
    def initUI(self):
        self.setGeometry(430, 200, 530, 430)
        self.setWindowTitle("Notes App")
        vbox = QVBoxLayout()
        vbox.addWidget(self.line)
        self.line.setAlignment(Qt.AlignmentFlag.AlignCenter)
        vbox.addWidget(self.line2)
        self.line2.setAlignment(Qt.AlignmentFlag.AlignCenter)
        vbox.addWidget(self.label)
        self.label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        vbox.addWidget(self.table)
        vbox.addStretch(1)
        vbox.addWidget(self.button)
        vbox.addWidget(self.button2)
        vbox.addWidget(self.button3)
        vbox.addWidget(self.button4)
        self.setLayout(vbox)
    def styleSheet(self):
        self.setStyleSheet("""
            QWidget {background-color:#143b3b}
            QPushButton#button:hover {background-color:grey}
            QPushButton {color:white;
            font-family: Verdana;
            font-weight: bold;
            font-size: 14px;
            border: 1px solid black;
            border-radius: 5px;
            }
        QLineEdit {color:white;
            font-family: Verdana;
            font-weight: bold;
            font-size: 14px;
            border: 1px solid black;
            border-radius: 5px;
            }
        QPushButton#button2:hover {background-color:grey}
        QPushButton#button3:hover {background-color:grey}
        QPushButton#button4:hover {background-color:grey}
        QTableWidget {color:white;
            font-family: Verdana;
            font-weight: bold;
            font-size: 13px;
            border: 1px solid black;
            border-radius: 5px;
            } 
        QHeaderView::section {background-color: #0f2c2c;
                color: white;
                font-family: Verdana;
                font-weight: bold;
                font-size: 16px;
                padding: 5px;}
        QLabel {color:white;
            font-family: Verdana;
            font-weight: bold;
            font-size: 14px;
            color: #00ffff;
            }
        """)
    def add_note(self):
        text = self.line.text()
        if text:
            self.conn.execute("INSERT INTO NotesTable(Notes) VALUES(?)",(text,))
            self.sql.commit()
            self.line.clear()
            self.show_notes()
        else:
            self.label.setText("Please Type Something First")
    def show_notes(self):
        self.conn.execute("SELECT ROWID,Notes,date_added FROM NotesTable order by ROWID")
        notes = self.conn.fetchall()
        self.table.setRowCount(len(notes))
        for row_index,row_data in enumerate(notes):
            note_id =row_data[0]
            note_text =row_data[1]
            date_text = row_data[2]
            id_item = QTableWidgetItem(str(note_id))
            note_item = QTableWidgetItem(note_text)
            date_item = QTableWidgetItem(date_text)
            id_item.setFlags(id_item.flags() ^ Qt.ItemFlag.ItemIsEditable)
            note_item.setFlags(note_item.flags() ^ Qt.ItemFlag.ItemIsEditable)
            date_item.setFlags(date_item.flags() ^ Qt.ItemFlag.ItemIsEditable)
            self.table.setItem(row_index,0,id_item)
            self.table.setItem(row_index,1,note_item)
            self.table.setItem(row_index,2,date_item)
        self.table.setColumnWidth(0,50)
        self.table.setColumnWidth(1,350)
        self.table.resizeRowsToContents()
    def delete_note(self):
        text = self.line2.text()
        if text:
            note_id = int(text)
            self.conn.execute("DELETE FROM NotesTable WHERE ROWID = ?",(note_id,))
            self.sql.commit()
            self.label.setText("Note Deleted")
            self.line2.clear()
            self.show_notes()
        else:
            self.label.setText("Please Type The ID First")
    def update_note(self):
        note_text = self.line.text()
        note_id = self.line2.text()
        if note_id and note_text:
            note_id_int= int(note_id)
            self.conn.execute("UPDATE NotesTable SET Notes = ? WHERE ROWID = ?",(note_text,note_id_int))
            self.sql.commit()
            self.label.setText("Note Updated")
            self.line2.clear()
            self.line.clear()
            self.show_notes()
        else:
            self.label.setText("Please Type in the requirements")

    def closeEvent(self, event):
        self.sql.close()
if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = notesApp()
    window.show()
    sys.exit(app.exec())
