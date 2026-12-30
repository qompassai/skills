local Hud = {}

function Hud:draw(score)
    local text = string.format("score: %d", score)
    print(text)
end

return Hud
