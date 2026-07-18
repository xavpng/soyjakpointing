import os
import io
import discord
from discord import app_commands
from discord.ext import commands
from PIL import Image
from dotenv import load_dotenv

# Load the bot token from the .env file
load_dotenv()
TOKEN = os.getenv("DISCORD_TOKEN")

# This is the image that will be stamped on top of whatever picture
# the user attaches. Put your overlay image in this same folder
# and name it exactly "overlay.png" (it can have transparency).
OVERLAY_PATH = "overlay.png"

intents = discord.Intents.default()
bot = commands.Bot(command_prefix="!", intents=intents)


@bot.event
async def on_ready():
    try:
        synced = await bot.tree.sync()
        print(f"Synced {len(synced)} command(s)")
    except Exception as e:
        print(f"Failed to sync commands: {e}")
    print(f"Logged in as {bot.user} — bot is online!")


def apply_overlay(base_bytes: bytes) -> discord.File:
    """Takes raw image bytes, stamps the overlay on top, returns a ready-to-send Discord file."""
    base_img = Image.open(io.BytesIO(base_bytes)).convert("RGBA")

    overlay_img = Image.open(OVERLAY_PATH).convert("RGBA")
    overlay_resized = overlay_img.resize(base_img.size)

    combined = Image.alpha_composite(base_img, overlay_resized)

    output_buffer = io.BytesIO()
    combined.save(output_buffer, format="PNG")
    output_buffer.seek(0)

    return discord.File(output_buffer, filename="overlay_result.png")


# --- Slash command: /overlay (attach an image yourself) ---
# allowed_installs/allowed_contexts make this usable in DMs and any server,
# even ones the bot itself was never added to (Discord's "User Install" feature).
@bot.tree.command(name="overlay", description="Stamp your custom overlay on top of an image")
@app_commands.describe(image="The image you want to add the overlay to")
@app_commands.allowed_installs(guilds=True, users=True)
@app_commands.allowed_contexts(guilds=True, dms=True, private_channels=True)
async def overlay(interaction: discord.Interaction, image: discord.Attachment):
    # Tell Discord "working on it" since image processing takes a moment
    await interaction.response.defer()

    if not image.content_type or not image.content_type.startswith("image/"):
        await interaction.followup.send("That doesn't look like an image file — please attach a photo/image.")
        return

    try:
        base_bytes = await image.read()
        file = apply_overlay(base_bytes)
        await interaction.followup.send(file=file)
    except FileNotFoundError:
        await interaction.followup.send(
            "The bot is missing its overlay image (overlay.png). Ask the bot owner to add it."
        )
    except Exception as e:
        await interaction.followup.send(f"Something went wrong: {e}")


# --- Right-click command: right-click any message with an image -> Apps -> Add Overlay ---
# This is what lets you reply/react to an existing image instead of re-uploading it.
@bot.tree.context_menu(name="Add Overlay")
@app_commands.allowed_installs(guilds=True, users=True)
@app_commands.allowed_contexts(guilds=True, dms=True, private_channels=True)
async def overlay_context_menu(interaction: discord.Interaction, message: discord.Message):
    await interaction.response.defer()

    image_attachment = next(
        (a for a in message.attachments if a.content_type and a.content_type.startswith("image/")),
        None,
    )

    if image_attachment is None:
        await interaction.followup.send("That message doesn't have an image attached to it.")
        return

    try:
        base_bytes = await image_attachment.read()
        file = apply_overlay(base_bytes)
        await interaction.followup.send(file=file)
    except FileNotFoundError:
        await interaction.followup.send(
            "The bot is missing its overlay image (overlay.png). Ask the bot owner to add it."
        )
    except Exception as e:
        await interaction.followup.send(f"Something went wrong: {e}")


if __name__ == "__main__":
    if not TOKEN:
        raise SystemExit(
            "No bot token found. Create a .env file (copy .env.example) and paste your token in."
        )
    bot.run(TOKEN)
