# syntax=docker/dockerfile:1

# Next.js `output: "standalone"` build for Fly.io. Three stages so the shipped
# image carries the server and its assets, not the toolchain.
ARG NODE_VERSION=24.18.0

FROM node:${NODE_VERSION}-slim AS base
ENV PNPM_HOME="/pnpm" PATH="/pnpm:$PATH"
RUN corepack enable
WORKDIR /app

FROM base AS deps
COPY package.json pnpm-lock.yaml pnpm-workspace.yaml ./
RUN pnpm install --frozen-lockfile

FROM base AS build
COPY --from=deps /app/node_modules ./node_modules
COPY . .
# The site's public address. Every canonical, hreflang, sitemap entry and the
# index/noindex switch derive from it (src/lib/seo.ts). NEXT_PUBLIC_ values are
# baked in at build time, so it is a build argument, set in fly.toml.
ARG NEXT_PUBLIC_SITE_URL
ENV NEXT_PUBLIC_SITE_URL=${NEXT_PUBLIC_SITE_URL} NEXT_TELEMETRY_DISABLED=1
# Tests run against the same address the build targets, so the price gate in
# faq.test.ts actually blocks a deploy instead of only a local check.
RUN pnpm test
RUN pnpm build

FROM base AS runtime
ENV NODE_ENV=production NEXT_TELEMETRY_DISABLED=1 PORT=3000
RUN groupadd --system --gid 1001 nodejs \
 && useradd --system --uid 1001 --gid nodejs nextjs
COPY --from=build /app/public ./public
COPY --from=build --chown=nextjs:nodejs /app/.next/standalone ./
COPY --from=build --chown=nextjs:nodejs /app/.next/static ./.next/static
USER nextjs
EXPOSE 3000
CMD ["node", "server.js"]
