local Inventory = { items = {} }

function Inventory:add(item, count)
    self.items[item] = (self.items[item] or 0) + count
end

function Inventory:count(item) return self.items[item] or 0 end

function Inventory:remove(item, count)
	local left = self:count(item) - count
	if left <= 0 then self.items[item] = nil else self.items[item] = left end
end

local msg = 'inventory ready'
print(msg)

return Inventory
