import Image from "next/image";
import type { Metadata } from "next";
import { notFound } from "next/navigation";
import { useLocale, useTranslations } from "next-intl";
import { getTranslations, setRequestLocale } from "next-intl/server";
import { use } from "react";
import { Breadcrumbs } from "@/components/Breadcrumbs";
import { PageLd } from "@/components/PageLd";
import { JsonLd } from "@/components/JsonLd";
import { ContactBlock } from "@/components/ContactBlock";
import { ProjectGallery } from "@/components/ProjectGallery";
import { RelatedProjects } from "@/components/RelatedProjects";
import { Link } from "@/i18n/navigation";
import type { AppPathname, Locale } from "@/i18n/routing";
import {
  getProjectBySlug,
  getProjectPhotos,
  getProjects,
  getProjectText,
  type Project,
} from "@/lib/content";
import { getPathname } from "@/i18n/navigation";
import { creativeWorkLd } from "@/lib/jsonld";
import { pageSeo } from "@/lib/metadata";
import { toCardData } from "@/lib/project-cards";
import { relatedProjects } from "@/lib/projects";

/**
 * One reference project. Dutch URL is the WordPress one, byte for byte
 * (`/zwembad-aquamar-katwijk`); English is `/en/references/<slug>`.
 *
 * Everything on the page is data: name, city and tags from `projects.json`
 * (each with its evidence), photographs from `project-images.json` in the old
 * page's order, text from `project-text.json` written from the old page. A
 * project whose page had only a title and photographs shows exactly that.
 */

export function generateStaticParams() {
  return getProjects().map((p) => ({ slug: p.slug }));
}

export async function generateMetadata({
  params,
}: {
  params: Promise<{ locale: Locale; slug: string }>;
}): Promise<Metadata> {
  const { locale, slug } = await params;
  const project = getProjectBySlug(slug);
  if (!project) return {};
  const t = await getTranslations({ locale, namespace: "projectPage" });
  const vars = { name: project.display_name, city: project.city ?? "" };
  return pageSeo({
    href: { pathname: "/project/[slug]", params: { slug } },
    locale,
    title: project.city ? t("metaTitle", vars) : t("metaTitleNoCity", vars),
    description: project.city
      ? t("metaDescription", vars)
      : t("metaDescriptionNoCity", vars),
    // The project's first photograph. A project with no photograph falls back to
    // the hero poster inside pageSeo rather than shipping an empty preview.
    image: getProjectPhotos(project.slug)[0]?.file,
    type: "article",
  });
}

export default function ProjectPage({
  params,
}: {
  params: Promise<{ locale: Locale; slug: string }>;
}) {
  const { locale, slug } = use(params);
  const project = getProjectBySlug(slug);
  if (!project) notFound();
  setRequestLocale(locale);
  return <ProjectBody project={project} />;
}

function ProjectBody({ project }: { project: Project }) {
  const t = useTranslations("projectPage");
  const tn = useTranslations("nav");
  const tb = useTranslations("branches");
  const tp = useTranslations("products");
  const tr = useTranslations("referencesPage");
  const locale = useLocale() as Locale;

  const photos = getProjectPhotos(project.slug);
  const [cover, ...rest] = photos;
  const text = getProjectText(project.slug)?.[locale] ?? { body: [], materials: [] };
  const name = project.display_name;
  const city = project.city;
  const alt = (n: number) =>
    city
      ? t("photoAlt", { name, city, n, total: photos.length })
      : t("photoAltNoCity", { name, n, total: photos.length });

  const related = relatedProjects(project, getProjects()).map((p) =>
    toCardData(p, {
      branchName: (b) => tb(`${b}.name`),
      productName: (x) => tp(`${x}.name`),
      alt: (n, c) => (c ? tr("photoAlt", { name: n, city: c }) : tr("photoAltNoCity", { name: n })),
    }),
  );

  const facts: Array<{ label: string; value: React.ReactNode }> = [];
  if (city) facts.push({ label: t("factCity"), value: city });
  if (project.branch) {
    facts.push({
      label: t("factBranch"),
      value: (
        <Link href={`/branch/${project.branch}` as AppPathname} className="text-brand-text underline-offset-4 hover:text-brand-deep hover:underline">
          {tb(`${project.branch}.name`)}
        </Link>
      ),
    });
  }
  if (project.products.length > 0) {
    facts.push({
      label: t("factProducts"),
      value: (
        <span className="flex flex-wrap gap-x-3 gap-y-1">
          {project.products.map((p) => (
            <Link key={p} href={`/product/${p}` as AppPathname} className="text-brand-text underline-offset-4 hover:text-brand-deep hover:underline">
              {tp(`${p}.name`)}
            </Link>
          ))}
        </span>
      ),
    });
  }
  if (text.materials.length > 0) {
    facts.push({
      label: t("factMaterials"),
      value: (
        <span className="grid gap-1">
          {text.materials.map((m) => (
            <span key={m}>{m}</span>
          ))}
        </span>
      ),
    });
  }

  return (
    <>
      {/* Title and description are built from the SAME two message variants
          `generateMetadata` uses, so the <title> and the WebPage node cannot
          describe the project differently. A project with no city gets the
          no-city variant, never a sentence with an empty gap in it. */}
      <PageLd
        href={{ pathname: "/project/[slug]", params: { slug: project.slug } }}
        title={city ? t("metaTitle", { name, city }) : t("metaTitleNoCity", { name })}
        description={
          city ? t("metaDescription", { name, city }) : t("metaDescriptionNoCity", { name })
        }
        image={photos[0]?.file}
      />

      {/* One completed job. `description` is the project's own first paragraph
          when the source page had one, and is omitted when it did not: there is
          no generated summary here, because a sentence nobody wrote is exactly
          the invented claim principle 6 forbids. Same for the branch in
          `about`, which is null for the ten projects whose source page does not
          support any of the six. */}
      <JsonLd
        nodes={[
          creativeWorkLd({
            name,
            city,
            pathname: getPathname({ href: { pathname: "/project/[slug]", params: { slug: project.slug } }, locale }),
            locale,
            description: text.body[0],
            about: project.branch ? tb(`${project.branch}.name`) : undefined,
            images: photos.map((photo) => photo.file),
          }),
        ]}
      />

      <Breadcrumbs
        label={tn("breadcrumb")}
        trail={[
          { href: "/", label: tn("homeShort") },
          { href: "/references", label: tn("references") },
        ]}
        current={name}
      />

      <section className="mx-auto w-full max-w-[var(--container)] px-6 pb-[var(--space-2xl)] pt-[var(--space-xl)] sm:px-8">
        <p
          className="text-xs font-medium uppercase text-brand-text"
          style={{ letterSpacing: "var(--tracking-label)" }}
        >
          {project.branch ? tb(`${project.branch}.name`) : t("eyebrow")}
        </p>
        <h1
          className="mt-4 max-w-[18ch] text-[clamp(2.25rem,6vw,4.5rem)] font-semibold text-ink"
          style={{
            lineHeight: "var(--leading-display)",
            letterSpacing: "var(--tracking-display)",
          }}
        >
          {name}
        </h1>
        {city ? <p className="mt-5 text-lg text-ink-70 sm:text-xl">{city}</p> : null}

        {cover ? (
          <div className="mt-[var(--space-2xl)] overflow-hidden rounded-[var(--radius-lg)] bg-ink-08">
            <Image
              src={cover.file}
              alt={alt(cover.order_on_page)}
              width={cover.width}
              height={cover.height}
              priority
              sizes="(max-width: 1248px) 100vw, 1248px"
              className="h-auto w-full"
            />
          </div>
        ) : null}
      </section>

      {text.body.length > 0 || facts.length > 0 ? (
        <section className="mx-auto w-full max-w-[var(--container)] px-6 pb-[var(--space-3xl)] sm:px-8">
          {/* Two columns only when there is text to fill the first one. A
              photo-only project (eight of the 36) gets the facts card alone,
              left-aligned, instead of an empty column with a card floating at
              the far right. */}
          <div
            className={
              text.body.length > 0
                ? "grid gap-12 lg:grid-cols-[minmax(0,1fr)_20rem] lg:gap-20"
                : "grid"
            }
          >
            {text.body.length > 0 ? (
              <div className="grid max-w-[var(--measure)] gap-5">
                {text.body.map((p) => (
                  <p key={p.slice(0, 48)} className="text-base text-ink-70 sm:text-lg">
                    {p}
                  </p>
                ))}
              </div>
            ) : null}
            {facts.length > 0 ? (
              <div className="w-full max-w-[24rem] rounded-[var(--radius-lg)] border border-ink-15 bg-paper p-6">
                <h2
                  className="text-xs font-medium uppercase text-ink-50"
                  style={{ letterSpacing: "var(--tracking-label)" }}
                >
                  {t("factsHeading")}
                </h2>
                <dl className="mt-4 grid gap-4">
                  {facts.map((f) => (
                    <div key={f.label} className="grid gap-1">
                      <dt className="text-sm text-ink-50">{f.label}</dt>
                      <dd className="m-0 text-base text-ink">{f.value}</dd>
                    </div>
                  ))}
                </dl>
              </div>
            ) : null}
          </div>
        </section>
      ) : null}

      <ProjectGallery heading={t("galleryHeading")} photos={rest} alt={alt} />

      <RelatedProjects heading={t("relatedHeading")} items={related} allLabel={t("allLink")} />

      <ContactBlock />
    </>
  );
}
