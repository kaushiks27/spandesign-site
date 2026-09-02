# Rich Results Test, what to paste (P-1, 02-09-2026)

Google's tool cannot fetch `spandesign-site.fly.dev`: that host serves `Disallow: /` on purpose
so the preview never gets indexed. So use the **Code** tab at https://search.google.com/test/rich-results
and paste one block below. Each is the structured data exactly as the page serves it.

## Home — `/`

Types: LocalBusiness, WebSite

```html
<script type="application/ld+json">
{
 "@context": "https://schema.org",
 "@graph": [
  {
   "@type": "LocalBusiness",
   "@id": "http://localhost:3100/#organization",
   "name": "SPANdesign",
   "legalName": "SPANdesign BV",
   "url": "http://localhost:3100/",
   "logo": "http://localhost:3100/brand/spandesign-logo.png",
   "image": "http://localhost:3100/brand/spandesign-logo.png",
   "description": "Spanplafonds, akoestische plafonds, gespannen wanden en lichtobjecten voor zwembaden, kantoren, scholen, hotels, musea en zorggebouwen. Uit Tilburg, in heel Nederland.",
   "telephone": "013 52 11 087",
   "email": "info@spandesign.nl",
   "address": {
    "@type": "PostalAddress",
    "streetAddress": "Ringbaan Oost 94",
    "postalCode": "5013 CD",
    "addressLocality": "Tilburg",
    "addressCountry": "NL"
   },
   "areaServed": {
    "@type": "Country",
    "name": "Nederland"
   }
  },
  {
   "@type": "WebSite",
   "@id": "http://localhost:3100/#website",
   "url": "http://localhost:3100/",
   "name": "SPANdesign",
   "inLanguage": "nl",
   "publisher": {
    "@id": "http://localhost:3100/#organization"
   }
  }
 ]
}
</script>
```

## Branch page, zwembad — `/branches/zwembad/`

Types: BreadcrumbList, LocalBusiness, Service, WebSite

```html
<script type="application/ld+json">
{
 "@context": "https://schema.org",
 "@graph": [
  {
   "@type": "LocalBusiness",
   "@id": "http://localhost:3100/#organization",
   "name": "SPANdesign",
   "legalName": "SPANdesign BV",
   "url": "http://localhost:3100/",
   "logo": "http://localhost:3100/brand/spandesign-logo.png",
   "image": "http://localhost:3100/brand/spandesign-logo.png",
   "description": "Spanplafonds, akoestische plafonds, gespannen wanden en lichtobjecten voor zwembaden, kantoren, scholen, hotels, musea en zorggebouwen. Uit Tilburg, in heel Nederland.",
   "telephone": "013 52 11 087",
   "email": "info@spandesign.nl",
   "address": {
    "@type": "PostalAddress",
    "streetAddress": "Ringbaan Oost 94",
    "postalCode": "5013 CD",
    "addressLocality": "Tilburg",
    "addressCountry": "NL"
   },
   "areaServed": {
    "@type": "Country",
    "name": "Nederland"
   }
  },
  {
   "@type": "WebSite",
   "@id": "http://localhost:3100/#website",
   "url": "http://localhost:3100/",
   "name": "SPANdesign",
   "inLanguage": "nl",
   "publisher": {
    "@id": "http://localhost:3100/#organization"
   }
  },
  {
   "@type": "Service",
   "@id": "http://localhost:3100/branches/zwembad/#service",
   "name": "Zwembad",
   "description": "Vocht, chloorlucht en galm tegelijk. Een gespannen doek dat tegen een natte omgeving kan, een dampafsluiting vormt en het geluid in het bad tempert.",
   "serviceType": "Zwembad",
   "url": "http://localhost:3100/branches/zwembad/",
   "inLanguage": "nl",
   "provider": {
    "@id": "http://localhost:3100/#organization"
   },
   "areaServed": {
    "@type": "Country",
    "name": "Nederland"
   },
   "image": "http://localhost:3100/branches/zwembad.jpg"
  },
  {
   "@type": "BreadcrumbList",
   "itemListElement": [
    {
     "@type": "ListItem",
     "position": 1,
     "name": "Home",
     "item": "http://localhost:3100/"
    },
    {
     "@type": "ListItem",
     "position": 2,
     "name": "Zwembad"
    }
   ]
  }
 ]
}
</script>
```

## FAQ — `/faq/`

Types: BreadcrumbList, FAQPage, LocalBusiness, WebSite

```html
<script type="application/ld+json">
{
 "@context": "https://schema.org",
 "@graph": [
  {
   "@type": "LocalBusiness",
   "@id": "http://localhost:3100/#organization",
   "name": "SPANdesign",
   "legalName": "SPANdesign BV",
   "url": "http://localhost:3100/",
   "logo": "http://localhost:3100/brand/spandesign-logo.png",
   "image": "http://localhost:3100/brand/spandesign-logo.png",
   "description": "Spanplafonds, akoestische plafonds, gespannen wanden en lichtobjecten voor zwembaden, kantoren, scholen, hotels, musea en zorggebouwen. Uit Tilburg, in heel Nederland.",
   "telephone": "013 52 11 087",
   "email": "info@spandesign.nl",
   "address": {
    "@type": "PostalAddress",
    "streetAddress": "Ringbaan Oost 94",
    "postalCode": "5013 CD",
    "addressLocality": "Tilburg",
    "addressCountry": "NL"
   },
   "areaServed": {
    "@type": "Country",
    "name": "Nederland"
   }
  },
  {
   "@type": "WebSite",
   "@id": "http://localhost:3100/#website",
   "url": "http://localhost:3100/",
   "name": "SPANdesign",
   "inLanguage": "nl",
   "publisher": {
    "@id": "http://localhost:3100/#organization"
   }
  },
  {
   "@type": "FAQPage",
   "@id": "http://localhost:3100/faq/#faq",
   "mainEntity": [
    {
     "@type": "Question",
     "name": "Wat zijn de designmogelijkheden?",
     "acceptedAnswer": {
      "@type": "Answer",
      "text": "Onze spanoplossingen kennen talloze toepassingen in allerlei stijlen. Het aantal vormen is onbeperkt: horizontaal, verticaal, rond, schuin en 3D. In kleur en motief is de keuze ruim, en de systemen zijn in veel uitvoeringen te krijgen."
     }
    },
    {
     "@type": "Question",
     "name": "Wat betekent modulair?",
     "acceptedAnswer": {
      "@type": "Answer",
      "text": "Onze spanoplossingen zijn onbeperkt demontabel en herplaatsbaar. Ze zijn te combineren met verlichting, klimaatbeheersing en sprinklerinstallaties. Alle spanproducten zijn flexibel en scherfvrij, worden met minimale inbouwdiepte gemonteerd en worden per ruimte op maat gemaakt."
     }
    },
    {
     "@type": "Question",
     "name": "Wat kan er akoestisch?",
     "acceptedAnswer": {
      "@type": "Answer",
      "text": "De akoestische plafonds bestaan uit een Microsorber perforatie die als geluidsabsorptie werkt. Dat haalt de geluidsreflecties en echo's weg die communicatie en concentratie in de weg zitten. De akoestische oplossing zelf blijft onzichtbaar, dus het design blijft vrij."
     }
    },
    {
     "@type": "Question",
     "name": "Kan verlichting erin?",
     "acceptedAnswer": {
      "@type": "Answer",
      "text": "Ja. Verlichtingsarmaturen zijn in een spanplafond van SPANdesign te integreren. Doorzichtige en lichtdoorlatende plafonds geven diffuus licht. De lichtplafonds halen ongeveer 76% lichttransmissie en zijn geschikt voor TL-armaturen, LED modules en projectie."
     }
    },
    {
     "@type": "Question",
     "name": "Kan het tegen vocht?",
     "acceptedAnswer": {
      "@type": "Answer",
      "text": "Ja. De plafonds kunnen in een natte en vochtige omgeving geplaatst worden. De folie zorgt voor een dampafsluiting en voor een decoratieve, onderhoudsvrije afwerking in vochtige ruimtes."
     }
    },
    {
     "@type": "Question",
     "name": "Zijn jullie spanproducten milieuvriendelijk?",
     "acceptedAnswer": {
      "@type": "Answer",
      "text": "Ja. Al onze producten zijn 100% recyclebaar en gaan lang mee."
     }
    },
    {
     "@type": "Question",
     "name": "Zijn jullie spanproducten veilig?",
     "acceptedAnswer": {
      "@type": "Answer",
      "text": "Ja. Al onze spanproducten zijn niet giftig en vrij van zware metalen. Ze zijn niet ontvlambaar en voldoen aan brandklasse B-s2-d0. Ook zijn onze producten hypoallergeen."
     }
    },
    {
     "@type": "Question",
     "name": "Is het gemakkelijk te onderhouden?",
     "acceptedAnswer": {
      "@type": "Answer",
      "text": "Ja. Montage en demontage zijn eenvoudig, dus u kunt altijd bij uw plafond. De spanplafonds zijn makkelijk te reinigen en antistatisch, dus stofvrij."
     }
    },
    {
     "@type": "Question",
     "name": "Hoe zit het met thermische isolatie?",
     "acceptedAnswer": {
      "@type": "Answer",
      "text": "Het spanplafond vormt samen met het plafond erboven een luchtlaag die warmte goed vasthoudt. Het is te combineren met thermische isolatie."
     }
    },
    {
     "@type": "Question",
     "name": "Hoe stabiel is het?",
     "acceptedAnswer": {
      "@type": "Answer",
      "text": "Gespannen producten van SPANdesign zijn geschikt voor het overspannen van grotere oppervlaktes. Er ontstaat geen extra belasting op de bestaande constructie, en het elastische, lichte materiaal komt na vervorming terug in de oorspronkelijke staat."
     }
    },
    {
     "@type": "Question",
     "name": "Hoe groot kan één doek zijn?",
     "acceptedAnswer": {
      "@type": "Answer",
      "text": "Tot ongeveer 50 m² maken wij een plafond uit één doek. Grotere oppervlaktes verdelen we in vlakken. Alle folies zijn met verschillende perforaties leverbaar, en al onze producten zijn door TNO getest op brandklasse 1."
     }
    }
   ]
  },
  {
   "@type": "BreadcrumbList",
   "itemListElement": [
    {
     "@type": "ListItem",
     "position": 1,
     "name": "Home",
     "item": "http://localhost:3100/"
    },
    {
     "@type": "ListItem",
     "position": 2,
     "name": "Veelgestelde vragen"
    }
   ]
  }
 ]
}
</script>
```

## Project page, Aquamar Katwijk — `/zwembad-aquamar-katwijk/`

Types: BreadcrumbList, CreativeWork, LocalBusiness, WebSite

```html
<script type="application/ld+json">
{
 "@context": "https://schema.org",
 "@graph": [
  {
   "@type": "LocalBusiness",
   "@id": "http://localhost:3100/#organization",
   "name": "SPANdesign",
   "legalName": "SPANdesign BV",
   "url": "http://localhost:3100/",
   "logo": "http://localhost:3100/brand/spandesign-logo.png",
   "image": "http://localhost:3100/brand/spandesign-logo.png",
   "description": "Spanplafonds, akoestische plafonds, gespannen wanden en lichtobjecten voor zwembaden, kantoren, scholen, hotels, musea en zorggebouwen. Uit Tilburg, in heel Nederland.",
   "telephone": "013 52 11 087",
   "email": "info@spandesign.nl",
   "address": {
    "@type": "PostalAddress",
    "streetAddress": "Ringbaan Oost 94",
    "postalCode": "5013 CD",
    "addressLocality": "Tilburg",
    "addressCountry": "NL"
   },
   "areaServed": {
    "@type": "Country",
    "name": "Nederland"
   }
  },
  {
   "@type": "WebSite",
   "@id": "http://localhost:3100/#website",
   "url": "http://localhost:3100/",
   "name": "SPANdesign",
   "inLanguage": "nl",
   "publisher": {
    "@id": "http://localhost:3100/#organization"
   }
  },
  {
   "@type": "CreativeWork",
   "@id": "http://localhost:3100/zwembad-aquamar-katwijk/#project",
   "name": "Zwembad Aquamar",
   "url": "http://localhost:3100/zwembad-aquamar-katwijk/",
   "inLanguage": "nl",
   "creator": {
    "@id": "http://localhost:3100/#organization"
   },
   "description": "Zwembad Aquamar heeft drie baden voor ontspanning, sport en recreatie. In het nieuwe zwembad is veel aandacht besteed aan het interieur, met typisch Katwijkse elementen.",
   "about": "Zwembad",
   "locationCreated": {
    "@type": "Place",
    "address": {
     "@type": "PostalAddress",
     "addressLocality": "Katwijk",
     "addressCountry": "NL"
    }
   },
   "image": [
    "http://localhost:3100/projects/zwembad-aquamar-katwijk/01.jpg",
    "http://localhost:3100/projects/zwembad-aquamar-katwijk/02.jpg",
    "http://localhost:3100/projects/zwembad-aquamar-katwijk/03.jpg",
    "http://localhost:3100/projects/zwembad-aquamar-katwijk/04.jpg",
    "http://localhost:3100/projects/zwembad-aquamar-katwijk/05.jpg",
    "http://localhost:3100/projects/zwembad-aquamar-katwijk/06.jpg",
    "http://localhost:3100/projects/zwembad-aquamar-katwijk/07.jpg",
    "http://localhost:3100/projects/zwembad-aquamar-katwijk/08.jpg",
    "http://localhost:3100/projects/zwembad-aquamar-katwijk/09.jpg",
    "http://localhost:3100/projects/zwembad-aquamar-katwijk/10.jpg",
    "http://localhost:3100/projects/zwembad-aquamar-katwijk/11.jpg",
    "http://localhost:3100/projects/zwembad-aquamar-katwijk/12.jpg",
    "http://localhost:3100/projects/zwembad-aquamar-katwijk/13.jpg",
    "http://localhost:3100/projects/zwembad-aquamar-katwijk/14.jpg"
   ]
  },
  {
   "@type": "BreadcrumbList",
   "itemListElement": [
    {
     "@type": "ListItem",
     "position": 1,
     "name": "Home",
     "item": "http://localhost:3100/"
    },
    {
     "@type": "ListItem",
     "position": 2,
     "name": "Referenties",
     "item": "http://localhost:3100/referenties/"
    },
    {
     "@type": "ListItem",
     "position": 3,
     "name": "Zwembad Aquamar"
    }
   ]
  }
 ]
}
</script>
```
