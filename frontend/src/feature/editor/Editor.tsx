import { useEditor, EditorContent } from '@tiptap/react';

import extentions from './extentions/editorExtensions';
import useEditorDocument from './hooks/useYjs';

import './style.css'

export default function useThinkEditor() {
  const { ydoc, provider } = useEditorDocument("test1")

  const editor = useEditor({
    extensions: extentions(ydoc, provider),
  })
  return editor;
}