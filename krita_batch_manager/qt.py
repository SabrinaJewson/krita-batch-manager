from typing import TYPE_CHECKING

if TYPE_CHECKING:
	from PyQt5 import QtCore, QtGui, QtWidgets
else:
	try:
		from PyQt6 import QtCore, QtGui, QtWidgets
	except ImportError:
		from PyQt5 import QtCore, QtGui, QtWidgets

QObject = QtCore.QObject
QPoint = QtCore.QPoint
QPointF = QtCore.QPointF
Qt = QtCore.Qt
QTimer = QtCore.QTimer
pyqtSignal = QtCore.pyqtSignal
qCritical = QtCore.qCritical
qInfo = QtCore.qInfo
qWarning = QtCore.qWarning

QKeyEvent = QtGui.QKeyEvent
QMouseEvent = QtGui.QMouseEvent
QPainter = QtGui.QPainter
QPaintEvent = QtGui.QPaintEvent
QPalette = QtGui.QPalette
QTransform = QtGui.QTransform

QAbstractItemView = QtWidgets.QAbstractItemView
QCheckBox = QtWidgets.QCheckBox
QComboBox = QtWidgets.QComboBox
QDialog = QtWidgets.QDialog
QDialogButtonBox = QtWidgets.QDialogButtonBox
QFileDialog = QtWidgets.QFileDialog
QFormLayout = QtWidgets.QFormLayout
QHBoxLayout = QtWidgets.QHBoxLayout
QInputDialog = QtWidgets.QInputDialog
QLabel = QtWidgets.QLabel
QLineEdit = QtWidgets.QLineEdit
QListWidget = QtWidgets.QListWidget
QListWidgetItem = QtWidgets.QListWidgetItem
QMainWindow = QtWidgets.QMainWindow
QMdiArea = QtWidgets.QMdiArea
QMenu = QtWidgets.QMenu
QMessageBox = QtWidgets.QMessageBox
QPushButton = QtWidgets.QPushButton
QSpinBox = QtWidgets.QSpinBox
QStyle = QtWidgets.QStyle
QStyleOption = QtWidgets.QStyleOption
QToolButton = QtWidgets.QToolButton
QVBoxLayout = QtWidgets.QVBoxLayout
QWidget = QtWidgets.QWidget
