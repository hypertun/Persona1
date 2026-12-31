<script setup>
import SectionHeading from './SectionHeading.vue'
import Icon from './Icon.vue'
import { openSource } from '../data/site.js'
</script>

<template>
  <section id="open-source" class="scroll-mt-24 py-20 sm:py-28">
    <div class="mx-auto max-w-6xl px-4 sm:px-6">
      <SectionHeading
        eyebrow="Open source & apps"
        title="Tools I build in public"
        lead="Side projects that show how I work — LLM middleware, natural-language data tooling, SEO utilities, and an Android API client released on Google Play."
      />

      <div class="mt-14 grid gap-5 md:grid-cols-2">
        <component
          :is="o.url ? 'a' : 'div'"
          v-for="o in openSource"
          :key="o.name"
          :href="o.url || undefined"
          :target="o.url ? '_blank' : undefined"
          :rel="o.url ? 'noopener' : undefined"
          class="panel panel-hover group p-6"
        >
          <div class="flex items-center justify-between gap-3">
            <h3 class="font-display text-lg font-semibold text-slate-100 group-hover:text-cyan-300">
              {{ o.name }}
            </h3>
            <span class="flex shrink-0 items-center gap-2">
              <span
                v-if="o.platform"
                class="rounded-md bg-cyan-400/10 px-2 py-1 font-mono text-[10px] uppercase tracking-widest text-cyan-300 ring-1 ring-cyan-400/30"
              >
                {{ o.platform }}
              </span>
              <Icon v-if="o.url" name="external-link" class="h-4 w-4 text-slate-500 group-hover:text-cyan-400" />
            </span>
          </div>
          <p class="mt-3 text-sm leading-relaxed text-slate-400">{{ o.description }}</p>
          <p v-if="o.url" class="mt-4 truncate font-mono text-xs text-slate-500">{{ o.url }}</p>
          <p v-else-if="o.platform" class="mt-4 font-mono text-xs text-slate-500">Shipped &amp; live on {{ o.platform }}</p>
        </component>
      </div>
    </div>
  </section>
</template>
