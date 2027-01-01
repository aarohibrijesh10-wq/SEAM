
extends Node

signal connected_to_seam
signal message_received(message: String)
signal disconnected_from_seam

# New authentication signal
signal auth_result_received(success: bool, action: String, message: String)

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

				match data.get("type", ""):

					"response":
						message_received.emit(
							str(data.get("text", ""))
						)

					"auth_result":
						auth_result_received.emit(
							bool(data.get("success", false)),
							str(data.get("action", "")),
							str(data.get("text", ""))
						)

					"error":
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


# Send login or registration requests to Python.
func send_auth_request(
	action: String,
	username: String,
	password: String
) -> void:

	if action != "login" and action != "register":
		print("Invalid authentication action.")
		return

	if socket.get_ready_state() != WebSocketPeer.STATE_OPEN:
		print("SEAM is not connected.")
		return

	var data = {
		"type": "auth_" + action,
		"username": username,
		"password": password
	}

	socket.send_text(JSON.stringify(data))
