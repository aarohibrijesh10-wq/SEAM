
extends Control

@onready var conversation_display: RichTextLabel = $ChatPanel/ChatLayout/ConversationDisplay
@onready var message_input: LineEdit = $ChatPanel/ChatLayout/InputRow/MessageInput
@onready var send_button: Button = $ChatPanel/ChatLayout/InputRow/SendButton

var seam_connection: Node


func _ready() -> void:
	$ChatIconButton.pressed.connect(_on_chat_icon_pressed)
	seam_connection = get_node("../..") as Node

	send_button.pressed.connect(_on_send_pressed)
	message_input.text_submitted.connect(_on_text_submitted)

	if seam_connection.has_signal("message_received"):
		seam_connection.connect("message_received", Callable(self, "_on_message_received"))
	
	else:
		push_error("SEAM connection script is missing from the root node.")
		return

	conversation_display.add_text("SEAM: Connection established. Ready to assist.\n\n")


func _on_send_pressed() -> void:
	send_user_message()


func _on_text_submitted(_text: String) -> void:
	send_user_message()


func send_user_message() -> void:
	var message = message_input.text.strip_edges()

	if message.is_empty():
		return

	conversation_display.add_text("YOU: " + message + "\n\n")

	message_input.clear()

	seam_connection.call("send_message", message)


func _on_message_received(message: String) -> void:
	conversation_display.add_text("SEAM: " + message + "\n\n")
func _on_chat_icon_pressed() -> void:
	$ChatPanel.visible = not $ChatPanel.visible
