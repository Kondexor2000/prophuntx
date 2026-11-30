-- Server-side startup smoke test. The CI runner detects this marker in srcds output.
timer.Simple(10, function()
	local failures = {}
	if engine.ActiveGamemode() ~= "prop_hunt" then
		table.insert(failures, "active gamemode is " .. tostring(engine.ActiveGamemode()))
	end
	if not istable(PHX) then
		table.insert(failures, "PHX shared namespace did not initialize")
	end
	if not istable(GAMEMODE) then
		table.insert(failures, "GAMEMODE did not initialize")
	end

	if #failures > 0 then
		print("PROPHUNTX_QA_FAIL: " .. table.concat(failures, "; "))
		return
	end

	print("PROPHUNTX_QA_PASS: server initialized prop_hunt on " .. game.GetMap())
	game.ConsoleCommand("quit\n")
end)
