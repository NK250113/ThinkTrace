import { Editor } from '@tiptap/react'
import type { CommandProps } from '@tiptap/core'
import { MarkerId } from '../markerCatalog'

export function formatToggle(editor: Editor, format: 'bold' | 'italic' | 'strike'): boolean {
  switch (format) {
    case 'bold':
      return editor.chain().focus().toggleBold().run()
    case 'italic':
      return editor.chain().focus().toggleItalic().run()
    case 'strike':
      return editor.chain().focus().toggleStrike().run()
    default:
      return false
  }
}


export function markerChange(editor: Editor, marker: MarkerId): boolean {
  const { state, view } = editor
  const { tr, selection } = state
  const { dispatch } = view
  const { from, to } = selection

  tr.doc.nodesBetween(from, to, (node, pos) => {
    if (node.type.name !== 'listItem') {
      return
    }

    tr.setNodeMarkup(pos, undefined, {marker: marker})
  })

  if (dispatch && tr.docChanged) {
    dispatch(tr)
  }

  return true
}