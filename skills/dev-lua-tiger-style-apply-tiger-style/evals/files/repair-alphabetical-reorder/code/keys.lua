local M = {}

local function alpha_lookup(name)
  return beta_lookup(name) .. "!"
end

local function beta_lookup(name)
  return "value:" .. name
end

function M.get(name)
  return alpha_lookup(name)
end

return M
