import asyncio
import importlib.resources
from pathlib import Path
from types import MethodType, SimpleNamespace

import discord
import pytest
from cynthia.bot.applications.tree import CommandTree
from cynthia.bot.bot import Bot
from cynthia.plugins import Plugin, PluginManager, read_manifest
from discord.ext import commands


@pytest.mark.parametrize("enabled", [False, True])
def test_music_commands_and_cog_are_loaded_only_when_plugin_enabled(enabled):
    async def run():
        plugin = read_manifest(
            Path(__file__).parents[1],
            Plugin("cydj", "https://github.com/serenagrace/cydj.git"),
        )
        plugins = PluginManager()
        if enabled:
            plugins.active["cydj"] = plugin
        client = commands.Bot(
            command_prefix="!", intents=discord.Intents.none(), tree_cls=CommandTree
        )
        client.plugins = plugins
        client._discover_cogs = MethodType(Bot._discover_cogs, client)
        discovered = client._discover_cogs(
            importlib.resources.files("cynthia.bot.cogs"), "cynthia.bot.cogs"
        )
        assert "cynthia.bot.cogs.music" not in discovered
        client._discover_cogs = lambda *_: []
        client.dman = SimpleNamespace()
        try:
            async with client:
                await Bot.load_cogs(client)
                _, errors = await client.tree.load_commands()
                assert not errors
                assert not plugins.errors
                assert ("cydj.cog" in client.extensions) is enabled
                assert (client.tree.get_command("music") is not None) is enabled
                if enabled:
                    cog = client.get_cog("MusicCog")
                    assert cog.manager is client.music
        finally:
            await client.close()

    asyncio.run(run())
