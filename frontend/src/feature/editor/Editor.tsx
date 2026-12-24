import { useEditor, EditorContent } from '@tiptap/react';

import extentions from './extentions/editorExtensions';
import useCollaboration from './hooks/useYjs';

import './style.css'

export default function useThinkEditor() {
  const { ydoc, provider } = useCollaboration("test1")

  const editor = useEditor({
    extensions: extentions(ydoc, provider),
  })
  return editor;
}