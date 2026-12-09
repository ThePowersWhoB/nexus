# Nexus — EIP-2535 Diamond Monorepo

**Nexus** is a Hardhat + Next.js monorepo that implements a modular, upgradeable smart contract architecture using the **EIP-2535 Diamond Proxy pattern**. It solves the problem of monolithic smart contracts that become impossible to upgrade, audit, and extend as they grow — by splitting functionality into independent "facets" that share a single on-chain address.

## The Problem

Traditional smart contract development deploys one contract per feature. As a system grows, this leads to:

- **Contract bloat**: A single contract exceeds the 24KB size limit
- **Upgrade risk**: Replacing a contract means migrating state and updating every external reference
- **High gas costs**: Every feature lives in one contract, even when only one is used
- **Poor auditability**: Hundreds of functions in one file are hard to review

## The Solution

Nexus uses the **EIP-2535 Diamond Proxy** — a single proxy contract that delegates calls to multiple "facet" contracts based on function selectors. Each facet is a focused, upgradeable module:

| Facet | Responsibility |
|-------|---------------|
| `StationDiamond.sol` | Diamond proxy entry point (`IDiamondCut`, `IDiamondLoupe`) |
| `StationDAO` | Governance and DAO operations |
| `StationTreasuryFacet` | Treasury and fund management |
| `StationFundraisingFacet` | Fundraising campaigns |
| `ReputationConverterFacet` | Reputation token conversion |
| `MicroLoanRepayFacet` | Micro-loan repayment handling |

All facets share one on-chain address (`chainId 31337` locally) and are wired through `Safe{Wallet}` transaction builder.

## Architecture

```
nexus/
├── packages/hardhat/     # Smart contracts, tests, deployment scripts
├── packages/nextjs/      # Frontend dApp (React 19, Vite, TypeScript)
├── .yarn/                # Yarn 3 PnP dependencies
├── hardhat.config.ts     # Hardhat configuration
├── package.json          # Monorepo root (yarn workspaces)
└── yarn.lock
```

## Getting Started

### Prerequisites

- Node.js v18 LTS
- Yarn v3 (`corepack enable`)

### Install

```bash
git clone https://github.com/ThePowersWhoB/nexus.git
cd nexus
yarn install
```

### Run a Local Chain

```bash
yarn chain          # Starts local Hardhat node (chainId 31337)
```

### Deploy Contracts

```bash
yarn deploy         # Deploys all Diamond facets to local network
yarn verify         # Verify contracts on block explorer
```

### Run the Frontend

```bash
yarn start          # Starts Next.js dev server on http://localhost:3000
```

### Run Tests

```bash
yarn test           # Runs Hardhat test suite
```

## License

MIT License — Copyright (c) 2026 Bonga Ngubo. See `LICENSE` for details.
