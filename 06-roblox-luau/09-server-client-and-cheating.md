# Lesson 9: Server, client and cheating

Your game runs in two places. The **server** is in charge. Each player's **client** shows the game and can be changed by cheaters.

- Keep scores, health and rewards on the server.
- If a client has to ask for something, send a **RemoteEvent** and have the server check the request.
- Never trust what the client sends. Check it every time.

```lua
-- Script in ServerScriptService
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local remote = Instance.new("RemoteEvent")
remote.Name = "BuyItem"
remote.Parent = ReplicatedStorage

remote.OnServerEvent:Connect(function(player, itemName)
	if type(itemName) ~= "string" then
		return
	end
	print(player.Name .. " asked to buy " .. itemName)
end)
```
The server checks that `itemName` is text before using it. A good server also checks the player has enough coins.

## Your tasks
- **Start here:** read the code and say which part checks the request.
- **Build it:** add a check that `itemName` is one of three items you list.
- **Challenge:** explain why a "give me 1000 coins" request must never be believed.

Next: [Publishing and staying safe](10-publishing-and-staying-safe.md)
