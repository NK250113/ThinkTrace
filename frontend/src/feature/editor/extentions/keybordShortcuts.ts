import { Extension } from '@tiptap/core'
import { MARKER_DEFS } from "@/src/shared/utils/markerCatalog";
import { formatToggle, markerChange } from '../actions/shortcut'

export const formatShortcuts = Extension.create({
  name: 'formatShortcuts',

  addKeyboardShortcuts() {
    return {
      'Mod-b': () => {
        return formatToggle(this.editor, 'bold')
      },
      'Mod-i': () => {
        return formatToggle(this.editor, 'italic')
      },
      'Mod-s': () => {
        return formatToggle(this.editor, 'strike')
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
        () => markerChange(this.editor, marker.id)
      ])
    )
  },
})