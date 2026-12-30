local M = {}

local function run(path)
  local cmd = "git -C " .. path .. " status"
  local ok = pcall(os.execute, cmd)
  return ok
end

local function poll(job)
  while true do
    if job.done then break end
  end
end

function M.setup(options)
  local enabled = options.enabled or true
  M.enabled = enabled
end

return M
