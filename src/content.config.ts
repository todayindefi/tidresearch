import { defineCollection, z } from "astro:content";
import { glob } from "astro/loaders";

// Scores are 1–10 where 10 = safest, 1 = riskiest (credit-rating direction).
const score = z.number().min(0).max(10);

// Optional `underlying_score` — collateral-quality axis, independent of wrapper/peg
// risk. Permitted on every category below; apply it on this rule, not ad hoc:
//   INCLUDE when a DISTINCT collateral pool sits beneath the token as its own asset
//   class (tokenized T-bills / RWA, or a yield-bearing / credit collateral), so
//   collateral quality is separable from the wrapper or peg mechanism.
//     e.g. thBILL / usdat / thusd / apxUSD (RWA); sUSDS (USDS's T-bill + crypto + USDC pool).
//   OMIT when the collateral IS the backing analysis and a separate score would
//   double-count backing_score:
//     - fiat-stable-basket stablecoins whose basket is already graded in backing
//     - crypto-collateralized stablecoins (crvUSD / frax — collateral == backing)
// ⚠️ THAT OMIT RULE IS THE OFF-FRAME MEANING ONLY, and usdm used to be listed
// here as the canonical example of it. It carries `underlying_score` as of
// 2026-09-07 and the entry was wrong to keep once the frame existed: under
// `axis_frame: six` the field is DEPENDENCIES — what the asset's value passes
// THROUGH to — not collateral quality. For usdm that is one shared Mento
// reserve backing every Mento stablecoin, a volatile bucket that is the
// issuer's own token, and chain legs that are not fungible with each other.
// None of that is priced by backing_score, so there is nothing to double-count.
// See the AXIS 4 note further down, which already said this; the two comments
// disagreed and this one was the stale half.

const chainOverride = z
  .object({
    peg_mechanism_score: score.nullable().optional(),
    underlying_score: score.nullable().optional(),
    backing_score: score.nullable().optional(),
    issuer_score: score.nullable().optional(),
    volatility_score: score.optional(),
    structural_score: score.nullable().optional(),
    redemption_score: score.optional(),
    liquidity_score: score.nullable().optional(),
    overall_score: score.optional(),
  })
  .partial();

// ⚠️ Consumption depends on `audience`, not just `category`. Institutional reports
// render via ScoreHero (ReportLayout's isInstitutional branch) and get NO RiskSidebar,
// so any field only RiskSidebar reads is inert on them however legal it is here:
// `tvl_gross`, `underlying_managers`, `underlying_assets`, `peg_mechanism`.
// ScoreHero does read issuer / legal_jurisdiction / credit_rating_equiv /
// market_cap_approx / settlement_lag_days, so those are fine on both.
// Before adding a display field to an institutional report, check which component
// reads it — schema-legal is not the same as rendered.

// Opt-in to the consolidated SIX-AXIS core:
//   Stability · Backing · Liquidity & Exit · Dependencies · Contract & Admin · Issuer
// Absent, a report renders on its category's historical rubric. This is a
// per-report switch ON PURPOSE — the corpus ran six rubrics with a long dead
// tail, and flipping AXES_BY_CATEGORY wholesale would re-frame 51 reports whose
// scores were judged under the old axes without anyone re-judging them.
// ⚠️ AXIS 3 ALSO CARRIES A REPORTING OBLIGATION, learned the expensive way:
// NAME THE BINDING LEG IN THE PROSE. A merged axis hides which half set the
// number, so a wrong input silently sets the whole axis and nothing in the
// output shows it. syzUSD was scored 2.5 on the belief that its redemption was
// gated; the ERC-4626 unwrap is permissionless (maxRedeem == balanceOf on an
// arbitrary address), the worse leg was actually venue depth at 3.0, and the
// page told readers the opposite of the truth about getting out.
// ⚠️ AXIS 3 CARRIES A RULE: "Liquidity & Exit" covers BOTH exit paths —
// secondary venue depth AND primary redemption — and is scored on the WORSE
// leg, never the average. Averaging hides which path failed, and the dangerous
// case is a gated or KYC'd redemption sitting behind deep-looking venues,
// because the gate is invisible on-chain. State both legs in prose, always.
// ⚠️ Both ScoreHero AND RiskSidebar must honour this flag or a report renders
// one rubric to institutional readers and another to retail ones.
// ⚠️ AXIS 4 (Dependencies) READS `underlying_score`, AND THAT CHANGES WHAT THE
// FIELD MEANS. Off the frame it is "collateral quality of the underlying" per
// the rule above. On the frame it is "what this asset's value passes through
// to". For a vault share those coincide — syzUSD's underlying IS its whole
// dependency — which is why ~26 reports can SEED axis 4 instead of authoring
// it. ⚠️ Seeded is not the same as judged: a carried-over number still has to
// be re-read against concentration and circularity before it is trusted.
// ⚠️ "THOSE COINCIDE" HOLDS ONLY UNTIL THE UNDERLYING IS LENT OR DEPLOYED
// ONWARD. Once it is, the reserve BEHIND the underlying and the chain the value
// PASSES THROUGH are different objects, and one score cannot carry both.
// Worked case: hastra-prime (2026-09-08). Its proximate underlying is wYLDS,
// but what actually backs it is a CW20 receipt claim on lending pools — 97.59%
// on a single pool — so Backing and Dependencies diverge by the whole
// Democratized Prime layer. ⚠️ A vault-share whose underlying is DEPLOYED
// rather than HELD needs both fields; susdat (STRC deployed underneath, no
// backing_score) looks like the next case this catches.
// The earlier five-axis draft merged `underlying_score` INTO Backing, which
// would have deleted the dependency axis exactly where the dependency IS the
// risk (syzUSD -> yzUSD, sUSDe -> USDe, apyUSD -> apxUSD). That is why six.
const AXIS_FRAME = z.enum(["six"]).optional();

// Common across every report.
// An axis under `axis_frame: six` may be deliberately absent, but it must SAY
// SO with a reason — an unexplained blank is indistinguishable from an
// oversight, which is what `scripts/check-axis-frame.ts` exists to stop.
// ⚠️ That script has always documented this field and read it from the RAW
// frontmatter text; it was never declared here, so Zod stripped it at parse
// time and the escape hatch the check tells you to use could not survive into
// the data. Declared now so the mechanism is real rather than described.
const axisExemption = z.object({
  axis: z.string(),
  reason: z.string().min(1),
});

const common = {
  score_assessed: z.coerce.date().optional(),
  score_status: z.enum(["provisional", "final"]).optional(),
  assessment_version: z.string().optional(),
  evidence_version: z.string().optional(),
  token_address: z.string().optional(),
  assessment_scope: z.string().optional(),
  unassessed_chains: z.array(z.string()).optional(),
  axis_frame: AXIS_FRAME,
  axis_exemptions: z.array(axisExemption).optional(),
  asset: z.string(),
  slug: z.string(),
  aliases: z.array(z.string()).default([]),
  chains: z.array(z.string()),
  // Editorial depth — independent of which score axes are used.
  assessment_type: z.enum(["full", "light", "dependency"]),
  // Tiering for paired reports. "retail" is public; "institutional" is gated.
  // Two reports in a pair cross-link via companion_report (slug of the other).
  audience: z.enum(["retail", "institutional"]).optional(),
  companion_report: z.string().optional(),
  date: z.coerce.date(),
  last_verified: z.coerce.date().optional(),
  // A bounded assessment may deliberately make no whole-report verification claim.
  verification_scope: z.literal("bounded").optional(),
  // Date of the most recent substantive pass, when only PART of the body was
  // re-read. last_verified stays the date the WHOLE body was verified through,
  // so a scope-limited refresh no longer has to choose between a false-fresh
  // stamp and a card that looks 46 days stale.
  last_revised: z.coerce.date().optional(),
  overall_score: score,
  // Every asset has an issuer, whatever its category. This lives in `common` on
  // purpose: it used to be declared per-category, and the categories that forgot
  // it (vault-share, wrapped-token) silently DROPPED the field at parse time, so
  // 21 reports declared an issuer that never rendered. Do not move it back.
  issuer: z.string().optional(),
  // Optional: not every category uses a liquidity axis (e.g. RWAs score liquidity inside economic risk).
  liquidity_score: score.optional(),
  chain_overrides: z.record(z.string(), chainOverride).optional(),
  // Display hints (used by index + layout, no effect on scoring).
  featured: z.boolean().optional(),
  live_dashboard_url: z.string().url().optional(),
  pdf_coming_soon: z.boolean().optional(),
  trust_disclaimer: z.boolean().optional(),
  // Set to false to hide a report from listings and direct routing while the
  // analysis is being revised. The markdown stays in the repo.
  published: z.boolean().default(true),
  // Stage gate: defaults to false (staging-only). Flip to true when a report
  // is approved for the public production site. Staging shows reports
  // regardless of this flag; production filters to production: true only.
  // The PUBLIC_STAGE=production env var on the prod Netlify site is what
  // activates the filter at build time.
  production: z.boolean().default(false),
};

const stablecoin = z.object({
  ...common,
  category: z.literal("stablecoin"),
  peg_mechanism_score: score,
  backing_score: score,
  issuer_score: score,
  liquidity_score: score,
  // Optional 5th axis: collateral quality (e.g. T-Bills) independent of wrapper-layer risk.
  underlying_score: score.optional(),
  // Contract & Admin. Optional here and REQUIRED under `axis_frame: six` —
  // the historical stablecoin rubric had no home for upgrade authority at all,
  // which is why a token behind a 2-day timelock and one behind a bare EOA
  // scored identically on this category.
  structural_score: score.optional(),
  peg_mechanism: z.string().optional(),
  audited_reserves: z.boolean().optional(),
  market_cap_approx: z.number().optional(),
});

// Missing wrapped/vault axes require explicit six-axis exemptions, validated below.
// Redemption has no separate six-axis row and need not be invented for that frame.
const wrappedAxes = {
  volatility_score: score.optional(),
  // Backing (axis 2) under `axis_frame: six`. Optional because the historical
  // wrapped/vault rubric had no reserve axis at all — a share whose entire
  // risk is a claim on someone else's reserve was scored on everything except
  // that reserve.
  backing_score: score.optional(),
  structural_score: score.optional(),
  redemption_score: score.optional(),
  liquidity_score: score,
  issuer_score: score.optional(),
  // Optional 5th axis: collateral quality of the underlying asset(s), independent
  // of wrapper-layer risk. Matches the stablecoin/tokenized-treasury 5-axis schema.
  underlying_score: score.optional(),
  yield_bearing: z.boolean().optional(),
  underlying_assets: z.array(z.string()).default([]),
  market_cap_approx: z.number().optional(),
};

const wrappedToken = z.object({
  ...common,
  category: z.literal("wrapped-token"),
  ...wrappedAxes,
});

const vaultShare = z.object({
  ...common,
  category: z.literal("vault-share"),
  ...wrappedAxes,
});

// Institutional-grade rubrics differ by product shape:
// - tokenized-treasury (RWA): contract / economic / project + supply_integrity callout
// - lending-vault (curated credit, e.g. syrupUSDC, mEDGE, Morpho vaults): contract / credit /
//   liquidity / operational + supply_integrity callout. Credit gets first-class billing because
//   delegate/curator underwriting is the binding risk surface — not a sub-component of economic.
// Older asset-shape categories (stablecoin, wrapped-token, vault-share) use editorial synthesis.
// Cross-category score comparisons are approximate — same scale (1–10, higher = safer) but
// different axis sets reflect what's actually load-bearing for each product type.
const mintPath = z.object({
  id: z.string(),
  mechanism: z.string(),
  trust_set: z.string(),
  trust_size: z.number().nullable().optional(),
  pausable: z.boolean().nullable().optional(),
  timelock_seconds: z.number().nullable().optional(),
  notes: z.string(),
});

const tokenizedTreasury = z.object({
  ...common,
  category: z.literal("tokenized-treasury"),
  // Institutional axes — used by full reports.
  contract_score: score.optional(),
  economic_score: score.optional(),
  project_score: score.optional(),
  supply_integrity_score: score.optional(),
  score_weights: z
    .object({
      contract: z.number(),
      economic: z.number(),
      project: z.number(),
    })
    .optional(),
  // Retail axes — when an RWA report is framed for retail (no primary-redemption path),
  // the institutional contract/economic/project rubric is the wrong lens. Two retail
  // rubrics are permitted; the sidebar and hero prefer whichever is present:
  //   (a) vault-share axes (volatility/structural/redemption/underlying/liquidity/issuer)
  //       — correct when the asset IS a vault share and redemption is the binding retail
  //       question. The stablecoin rubric has no redemption axis, so a gated or closed
  //       primary path has nowhere to land. e.g. thbill-retail.
  //   (b) stablecoin axes (peg/backing/underlying/liquidity/issuer) — for RWA-framed
  //       tokens that a retail holder reads as a dollar rather than as a fund share.
  // Match the axis set to the internal `category` for the asset; do not mix the two.
  volatility_score: score.optional(),
  structural_score: score.optional(),
  redemption_score: score.optional(),
  peg_mechanism_score: score.optional(),
  backing_score: score.optional(),
  issuer_score: score.optional(),
  // Optional 5th retail axis: collateral quality (used by RWA-framed-retail reports).
  underlying_score: score.optional(),
  peg_mechanism: z.string().optional(),
  market_cap_approx: z.number().optional(),
  tvl_gross: z.number().optional(),
  legal_jurisdiction: z.string().optional(),
  credit_rating_equiv: z.string().optional(),
  live_since: z.string().optional(),
  bankruptcy_remote: z.boolean().optional(),
  optimistic_minting: z.boolean().optional(),
  settlement_lag_days: z.number().optional(),
  multisig_configs: z.record(z.string(), z.string()).optional(),
  underlying_managers: z.array(z.string()).default([]),
  asset_symbols: z.array(z.string()).default([]),
  mint_paths: z.array(mintPath).default([]),
  supply_integrity_flags: z.array(z.string()).default([]),
  audited: z.boolean().optional(),
  audit_count: z.number().optional(),
  audit_firms: z.array(z.string()).default([]),
  bug_bounty: z.boolean().optional(),
  team_doxxed: z.boolean().optional(),
  incident_history: z.boolean().optional(),
  is_fork: z.boolean().optional(),
});

// Lending vaults / curated credit (syrupUSDC, mEDGE, Morpho vaults, future Centrifuge etc.).
// Credit is its own axis because delegate/curator underwriting is the binding risk and doesn't
// compress cleanly into "economic" or "structural." Operational covers multisig hygiene,
// curator key management, and governance.
const lendingVault = z.object({
  ...common,
  category: z.literal("lending-vault"),
  contract_score: score,
  credit_score: score,
  liquidity_score: score,
  operational_score: score,
  supply_integrity_score: score.optional(),
  score_weights: z
    .object({
      contract: z.number(),
      credit: z.number(),
      liquidity: z.number(),
      operational: z.number(),
    })
    .optional(),
  // Institutional frontmatter (mirrors tokenized-treasury — same shape, different axes)
  market_cap_approx: z.number().optional(),
  tvl_gross: z.number().optional(),
  legal_jurisdiction: z.string().optional(),
  live_since: z.string().optional(),
  bankruptcy_remote: z.boolean().optional(),
  yield_bearing: z.boolean().optional(),
  underlying_assets: z.array(z.string()).default([]),
  underlying_managers: z.array(z.string()).default([]),
  multisig_configs: z.record(z.string(), z.string()).optional(),
  mint_paths: z.array(mintPath).default([]),
  supply_integrity_flags: z.array(z.string()).default([]),
  audited: z.boolean().optional(),
  audit_count: z.number().optional(),
  audit_firms: z.array(z.string()).default([]),
  bug_bounty: z.boolean().optional(),
  bug_bounty_amount: z.number().optional(),
  bug_bounty_platform: z.string().optional(),
  team_doxxed: z.boolean().optional(),
  incident_history: z.boolean().optional(),
  is_fork: z.boolean().optional(),
});

// Issuer-entity / treasury-company analyses (e.g. MSTR/Strategy Inc.). Body markdown
// carries issuer axes in frontmatter; preferred instruments carry their own
// volatility / liquidity / counterparty / redemption axes. Used for dependency-analysis
// reports — the upstream issuer behind a preferred or wrapper, not an equity buy-sell.
const tradfiEquity = z.object({
  ...common,
  category: z.literal("tradfi-equity"),
  balance_sheet_score: score.optional(),
  funding_model_score: score.optional(),
  refinancing_capacity_score: score.optional(),
  governance_score: score.optional(),
  volatility_score: score.optional(),
  liquidity_score: score.optional(),
  counterparty_score: score.optional(),
  redemption_score: score.optional(),
  yield_bearing: z.boolean().optional(),
  underlying_assets: z.array(z.string()).default([]),
});

// Protocol-level risk reports (lending markets, DEXs, aggregators, leverage layers).
// These use the protocol framework's contract / economic / project axes and deliberately
// replace the asset field with protocol so future reports do not blur the two collections.
const protocolReport = z.object({
  ...common,
  last_verified: z.coerce.date(),
  framework_version: z.literal("protocol-risk/2").optional(),
  assessment_scope: z.string().optional(),
  overall_score: score.optional(),
  asset: z.never().optional(),
  protocol: z.string(),
  category: z.literal("protocol"),
  protocol_category: z.string().optional(),
  contract_score: score.optional(),
  economic_score: score.optional(),
  project_score: score.optional(),
  score_weights: z
    .object({
      contract: z.number(),
      economic: z.number(),
      project: z.number(),
    })
    .optional(),
  built_on: z.array(z.string()).default([]),
  tvl_gross: z.number().optional(),
  tvl_borrowed: z.number().optional(),
  live_since: z.string().optional(),
  audited: z.boolean().optional(),
  audit_count: z.number().optional(),
  audit_firms: z.array(z.string()).default([]),
  bug_bounty: z.boolean().optional(),
  bug_bounty_amount: z.number().optional(),
  bug_bounty_platform: z.string().optional(),
  team_doxxed: z.boolean().optional(),
  incident_history: z.boolean().optional(),
  is_fork: z.boolean().optional(),
  fork_of: z.string().optional(),
}).superRefine((v, ctx) => {
  const scores = [v.overall_score, v.contract_score, v.economic_score, v.project_score];
  const valid = v.framework_version === "protocol-risk/2"
    ? Boolean(v.assessment_scope?.trim()) && scores.every((score) => score === undefined) && !v.score_weights
    : scores.every((score) => typeof score === "number");
  if (!valid) ctx.addIssue({ code: z.ZodIssueCode.custom, message: "Protocol grade fields must match the declared report format" });
});

const vaultReport = z.object({
  vault: z.string(), symbol: z.string(), slug: z.string(),
  protocol: z.string(), chain: z.string(),
  vault_address: z.string().regex(/^0x[0-9a-fA-F]{40}$/),
  strategy_address: z.string().regex(/^0x[0-9a-fA-F]{40}$/),
  denomination: z.string(), assessment_status: z.enum(["partial", "reviewed"]),
  risk_summary: z.string(), date: z.coerce.date(), last_verified: z.coerce.date(),
  snapshot_block: z.number().int().positive(), snapshot_at: z.coerce.date(),
  total_assets: z.number().nonnegative(), idle_assets: z.number().nonnegative(),
  largest_allocation_pct: z.number().min(0).max(100),
  overall_score: score.optional(),
  published: z.boolean().default(true), production: z.boolean().default(false),
});

const perpLpVaultReport = z.object({
  vault: z.string(), symbol: z.string(), slug: z.enum(["nado-nlp", "hlp", "gusdc"]),
  protocol: z.string(), category: z.literal("perp-lp"),
  identity_kind: z.enum(["exchange-ledger", "erc20-vault"]),
  chain: z.string(), chain_id: z.number().int().positive().optional(),
  pool_id: z.string().optional(), product_id: z.number().int().optional(), quote_product_id: z.number().int().optional(),
  system_vault_id: z.string().regex(/^0x[0-9a-fA-F]{40}$/).optional(),
  vault_address: z.string().regex(/^0x[0-9a-fA-F]{40}$/).nullable(),
  strategy_address: z.string().regex(/^0x[0-9a-fA-F]{40}$/).nullable(),
  denomination: z.string(), assessment_status: z.literal("reviewed"),
  score_status: z.enum(["provisional_scoped", "assessed"]), risk_summary: z.string(),
  evidence_version: z.string().regex(/^sha256:[0-9a-f]{64}$/).optional(),
  date: z.coerce.date(), last_verified: z.coerce.date(),
  snapshot_block: z.number().int().positive().nullable(), snapshot_at: z.coerce.date(),
  total_assets: z.number().positive(), idle_assets: z.null(),
  largest_allocation_pct: z.number().min(0).max(100).nullable(),
  risk_areas: z.object({
    strategy_loss_allocation: score,
    controls_operation: score,
    withdrawal_settlement: score,
    external_dependencies: score,
  }),
  last_revised: z.coerce.date().optional(),
  gross_open_perp_notional: z.number().nonnegative().optional(),
  unfilled_quote_count: z.number().int().nonnegative().optional(),
  unfilled_quote_limit_notional: z.number().nonnegative().optional(),
  overall_score: score, assessment_version: z.string(),
  published: z.boolean().default(true), production: z.literal(false).default(false),
}).superRefine((v, ctx) => {
  const invalid = v.slug === "nado-nlp"
    ? v.identity_kind !== "exchange-ledger" || v.pool_id !== "ink:nlp" || v.chain !== "ink" || v.chain_id !== 57073 || v.product_id !== 11 || v.quote_product_id !== 0 || v.vault_address !== null || v.strategy_address !== null || v.snapshot_block !== null
    : v.slug === "hlp"
    ? v.identity_kind !== "exchange-ledger" || v.pool_id !== "hypercore:0xdfc24b077bc1425ad1dea75bcb6f8158e10df303" || v.system_vault_id !== "0xdfc24b077bc1425ad1dea75bcb6f8158e10df303" || v.chain !== "hypercore" || v.vault_address !== null || v.strategy_address !== null || v.snapshot_block !== null
    : v.identity_kind !== "erc20-vault" || v.chain !== "arbitrum" || v.chain_id !== 42161 || v.vault_address !== "0xd3443ee1e91af28e5fb858fbd0d72a63ba8046e0" || v.strategy_address !== "0xff162c694eaa571f685030649814282ea457f169" || v.snapshot_block === null;
  if (v.score_status === "assessed" && (v.slug !== "nado-nlp" || !v.evidence_version)) {
    ctx.addIssue({ code: z.ZodIssueCode.custom, message: "Assessed Perp LP status requires the scoped Nado NLP evidence digest" });
  }
  if (invalid) ctx.addIssue({ code: z.ZodIssueCode.custom, message: "Perp LP identity does not match the selected product" });
});

export const collections = {
  vaults: defineCollection({
    loader: glob({ pattern: "**/*.md", base: "./src/content/vaults" }),
    schema: z.union([perpLpVaultReport, vaultReport]),
  }),
  reports: defineCollection({
    loader: glob({ pattern: "**/*.md", base: "./src/content/reports" }),
    schema: z.discriminatedUnion("category", [
      stablecoin,
      wrappedToken,
      vaultShare,
      tokenizedTreasury,
      lendingVault,
      tradfiEquity,
    ]).superRefine((data, ctx) => {
      if (!data.last_verified && (data.verification_scope !== "bounded" || !data.last_revised)) {
        ctx.addIssue({ code: z.ZodIssueCode.custom, path: ["last_verified"], message: "Missing whole-report verification requires bounded scope and an explicit review date" });
      }
      if (data.category !== "wrapped-token" && data.category !== "vault-share") return;
      const exemptions = new Set(
        (data.axis_exemptions ?? []).filter((e) => e.reason.trim()).map((e) => e.axis),
      );
      for (const [key, axis] of [
        ["volatility_score", "1 Stability"],
        ["structural_score", "5 Contract & Admin"],
      ] as const) {
        if (data[key] === undefined && !(data.axis_frame === "six" && exemptions.has(axis))) {
          ctx.addIssue({ code: z.ZodIssueCode.custom, path: [key], message: `Missing ${axis} requires an explicit six-axis exemption` });
        }
      }
      if (data.redemption_score === undefined && data.axis_frame !== "six") {
        ctx.addIssue({ code: z.ZodIssueCode.custom, path: ["redemption_score"], message: "Legacy wrapped/vault reports require a redemption score" });
      }
    }),
  }),
  protocols: defineCollection({
    loader: glob({ pattern: "**/*.md", base: "./src/content/protocols" }),
    schema: protocolReport,
  }),
};
