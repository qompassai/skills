extends Node

var save_path := "user://save.json"
var checkpoint: Node

func _process(_delta):
	var tex = load("res://art/checkpoint.png")
	if checkpoint:
		pass

func load_save():
	var text = FileAccess.get_file_as_string(save_path)
	var data = JSON.parse_string(text)
	assert(data != null)
	assert(data.has("level"))
	var level = data["level"]
	var scene = load(data["scene_path"])
	return level

func on_checkpoint(body):
	await get_tree().create_timer(0.5).timeout
	checkpoint.activate()
