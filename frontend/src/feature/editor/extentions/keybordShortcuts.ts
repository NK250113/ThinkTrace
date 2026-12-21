import { Extension } from '@tiptap/core'
import { MARKER_DEFS } from "@/src/shared/utils/markerCatalog";

export const formatShortcuts = Extension.create({
  name: 'formatShortcuts',

  addKeyboardShortcuts() {
    return {
      'Mod-b': () => {
        return this.editor.chain().focus().toggleBold().run()
      },
      'Mod-i': () => {
        return this.editor.chain().focus().toggleItalic().run()
      },
      'Mod-s': () => {
        return this.editor.chain().focus().toggleStrike().run()
      },
    }
  },
})

export const markerShortcuts = Extension.create({
  name: 'markerShortcuts',

  addKeyboardShortcuts() {
    return Object.fromEntries(
      MARKER_DEFS.map((marker) => [
        `Alt-${marker.prefix}`,
        () => {
          return this.editor.chain().focus().updateSelectedListItems({marker: marker.id}).run()
        },
      ])
    )
  },
})