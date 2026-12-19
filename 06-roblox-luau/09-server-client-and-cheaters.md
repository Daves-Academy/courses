# Lesson 9: Server, client and cheaters

Your game runs in two places. The **server** is in charge of the rules. Each player's **client** shows the game and sends their choices. Cheaters can change anything on their own client, so the server must never believe it.

- Keep **scores, health, money and rewards** on the server.
- When a client needs something done, it **asks** the server using a **RemoteEvent**.
- The server **checks** the request every time, then decides.

#### A RemoteEvent
In **ReplicatedStorage**, add a **RemoteEvent** and name it `BuyItem`.

A LocalScript (client), such as in a button:

```lua
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local buyItem = ReplicatedStorage:WaitForChild("BuyItem")

script.Parent.Activated:Connect(function()
	buyItem:FireServer("Sword")
end)
```

A Script in **ServerScriptService** (server):

```lua
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local buyItem = ReplicatedStorage:WaitForChild("BuyItem")

local PRICES = { Sword = 5, Shield = 3 }

buyItem.OnServerEvent:Connect(function(player, itemName)
	if type(itemName) ~= "string" then
		return
	end
	local price = PRICES[itemName]
	if not price then
		return
	end
	local coins = player.leaderstats.Coins
	if coins.Value < price then
		return
	end
	coins.Value -= price
	print(player.Name .. " bought " .. itemName)
end)
```
The server checks that:
1. the item name is text,
2. the item exists in its **own** price list,
3. the player can afford it.

The client **never says the price**. The server knows it. If the client sent the price, a cheater would send `0`.

#### Rules
- Validate type, range and existence of everything that arrives.
- Don't give the client more than it needs to know.
- Slow things down (a **cooldown**) so a request can't be spammed.

#### Accept that some will try
Any game that becomes popular gets cheaters. Good design means a cheater can only do what a normal player can do.

## Watch out
- Letting the client send the price, the damage or the amount.
- Not checking the type of the data received.
- Giving rewards from a LocalScript.
- Trusting a request because "no honest player would send that".

## Try these

1. (easy) Make the RemoteEvent, the client script and the server script, and watch the Output.
2. (easy) Say which parts of the code run on the client and which on the server.
3. (medium) Add a third item to the price list.
4. (medium) Make the server refuse unknown item names, and test it by sending one.
5. (medium) Add a message to the player's screen when a purchase succeeds or fails (hint: use a second RemoteEvent from the server).
6. (hard) Add a cooldown of one second per player.
7. (hard) Explain why the client must not send the price.
8. (hard) Write what a cheater could do if you let the client set its own coins.

## Check yourself

1. Who is in charge of the game rules, the server or the client?
2. What does `FireServer` do?
3. Why must the server check every request?
4. Where should the price list live?

<details><summary>Answers</summary>

1. The server.
2. Sends a request from a client to the server.
3. A cheater can send anything.
4. On the server.

</details>

---
Previous: [Screens and text (GUI)](08-screens-and-text-gui.md) | [Back to the course](README.md) | Next: [Saving progress](10-saving-progress.md)

Found a mistake, or something that isn't clear? [Tell us](https://github.com/Daves-Academy/courses/issues).
