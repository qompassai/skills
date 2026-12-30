extends Node

signal item_collected

@onready @export var starting_items: Dictionary = {}
var items: Dictionary = {}

func _ready():
	connect("item_collected", Callable(self, "_on_item"))

func _on_item():
	pass

func add_item(id, count):
	items[id] = items.get(id, 0) + count
	emit_signal("item_collected")

func prune_empty():
	for id in items:
		if items[id] <= 0:
			items.erase(id)
