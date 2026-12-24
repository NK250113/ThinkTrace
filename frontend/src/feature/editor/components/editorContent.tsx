import { EditorContent } from '@tiptap/react';

import useEditor from "../Editor";

type EditorProps = {
  className?: string;
}
export default function editorContent({className=""}: EditorProps) {
  const editor = useEditor();

  return (
    <div>
      <EditorContent editor={editor} className={`[&_.tiptap]:p-8`}/>
      <button onClick={()=>{console.log(editor.commands.toggleBulletList())}}>リストに</button>
      <button onClick={()=>{console.log(editor.getJSON())}}>JSONを出力</button>
    </div>
  )
}