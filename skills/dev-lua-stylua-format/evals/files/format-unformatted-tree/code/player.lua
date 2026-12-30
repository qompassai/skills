local Player = {}
Player.__index = Player

function Player.new(name, hp)
	local self = setmetatable({}, Player)
	self.name = name
	self.hp = hp
		if hp <= 0 then self.alive = false else self.alive = true end
	return self
end

function Player:greet() print('hello ' .. self.name) end

function Player:describe()
    return string.format('%s has %d hit points and is ready for a very long adventure today', self.name, self.hp)
end

return Player
