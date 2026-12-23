
extends Node

signal connected_to_seam
signal message_received(message: String)
signal disconnected_from_seam

var socket := WebSocketPeer.new()
var server_url := "ws://127.0.0.1:8765"
var was_connected := false

func _ready() -> void:
	print("SEAM CONNECTION SCRIPT STARTED")
	connect_to_seam()

func connect_to_seam() -> void:
	var error = socket.connect_to_url(server_url)

	if error != OK:
		print("SEAM connection failed: ", error)
		return

	print("Connecting to SEAM...")


func _process(_delta: float) -> void:
	socket.poll()

	var state = socket.get_ready_state()

	if state == WebSocketPeer.STATE_OPEN:
		if not was_connected:
			was_connected = true
			connected_to_seam.emit()
			print("Connected to SEAM!")

		while socket.get_available_packet_count() > 0:
			var raw_message = socket.get_packet().get_string_from_utf8()
			var data = JSON.parse_string(raw_message)

			if data is Dictionary:
				if data.get("type") == "response":
					message_received.emit(data.get("text", ""))
				elif data.get("type") == "error":
					print("SEAM error: ", data.get("text", ""))

	elif state == WebSocketPeer.STATE_CLOSED:
		if was_connected:
			was_connected = false
			disconnected_from_seam.emit()
			print("Disconnected from SEAM.")


func send_message(message: String) -> void:
	if socket.get_ready_state() == WebSocketPeer.STATE_OPEN:
		var data = {
			"type": "message",
			"text": message
		}

		socket.send_text(JSON.stringify(data))
	else:
		print("SEAM is not connected.")
