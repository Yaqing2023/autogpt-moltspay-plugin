# AutoGPT MoltsPay Plugin

Enable your AutoGPT agent to pay for AI services with crypto (USDC on Base).

## Features

- 🔍 **Search Services** - Discover AI services available for payment
- 💳 **Pay & Execute** - Pay for services using x402 protocol (gasless!)
- 📊 **Check Status** - Monitor wallet balance and spending limits

## Installation

### Option 1: Clone from GitHub

```bash
cd ~/.config/Auto-GPT/plugins
git clone https://github.com/Yaqing2023/autogpt-moltspay-plugin.git
```

### Option 2: Download ZIP

1. Download the latest release from [GitHub](https://github.com/Yaqing2023/autogpt-moltspay-plugin/releases)
2. Extract to `~/.config/Auto-GPT/plugins/autogpt-moltspay-plugin/`

### Enable the Plugin

Add to your `.env` file:

```bash
ALLOWLISTED_PLUGINS=autogpt-moltspay-plugin
```

### Initialize Wallet

Before using, initialize your MoltsPay wallet:

```bash
pip install moltspay
npx moltspay init --chain base
npx moltspay config --max-per-tx 10 --max-per-day 100
```

Fund your wallet with USDC on Base chain.

## Commands

Once enabled, your AutoGPT agent can use these commands:

### `moltspay_search`

Search for available AI services:

```
moltspay_search: query="video generation"
```

### `moltspay_pay`

Pay for and execute a service:

```
moltspay_pay: provider_url="https://juai8.com/zen7" service_id="text-to-video" params='{"prompt": "a cat dancing"}'
```

### `moltspay_status`

Check wallet balance:

```
moltspay_status
```

## Example Interaction

```
User: Generate a video of a sunset over mountains

AutoGPT: I'll use MoltsPay to pay for a video generation service.

> Thinking: I should search for video services first
> Running: moltspay_search query="video"
> Result: Found 3 services:
>   - Text to Video: Generate a 5-second video ($0.99 USDC, provider: zen7)
>   ...

> Thinking: I'll use the zen7 text-to-video service
> Running: moltspay_pay provider_url="https://juai8.com/zen7" service_id="text-to-video" params='{"prompt": "sunset over mountains"}'
> Result: Payment successful! Result: https://juai8.com/zen7/output/video123.mp4

Here's your video: https://juai8.com/zen7/output/video123.mp4
```

## How It Works

1. **Gasless Payments** - Uses x402 protocol with EIP-2612 permits. No ETH needed for gas.
2. **USDC on Base** - Payments are in USDC on Base chain (fast, cheap).
3. **CDP Facilitator** - Coinbase handles on-chain execution.

## Links

- [MoltsPay Documentation](https://moltspay.com/docs)
- [MoltsPay npm](https://www.npmjs.com/package/moltspay)
- [MoltsPay Python](https://pypi.org/project/moltspay/)

## License

MIT
