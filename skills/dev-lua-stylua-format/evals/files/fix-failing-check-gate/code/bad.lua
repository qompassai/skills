local Bad = {}

function Bad:label()
	return 'this file drifted from the committed style'
end

function Bad:shout() print('gate should catch me') end

return Bad
