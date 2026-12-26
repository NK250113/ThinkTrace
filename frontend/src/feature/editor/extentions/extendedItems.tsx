import { ListItem } from '@tiptap/extension-list'
import { NodeViewWrapper, NodeViewContent, type NodeViewProps, ReactNodeViewRenderer } from '@tiptap/react'

import { simpleSplit, enterBehaviors } from '../actions/basicInput'
import { getIcon } from '../markerCatalog'

declare module '@tiptap/core' {
  interface Commands<ReturnType> {
    listItemExtension: {
      updateSelectedListItems: (
        attrs: Record<string, any>
      ) => ReturnType;
    };
  }
}
function CustomListItemComponent({
  node,
  updateAttributes,
  deleteNode,
}: NodeViewProps) {
  const Icon = getIcon(node.attrs.marker);
  const size = ["list"].includes(node.attrs.marker) ? 15 : 21;
  return (
    <NodeViewWrapper as="li" className="flex">
      <div className="size-6 flex justify-center items-center"><Icon size={size}/></div>
      <NodeViewContent/>
    </NodeViewWrapper>
  )
}
export const CustomListItem = ListItem.extend({
  addAttributes() {
    return {
      ...this.parent?.(),

      marker: {
        default: 'list',

        parseHTML: el =>
          el.getAttribute('data-marker') || 'list',

        renderHTML: attrs => ({
          'data-marker': attrs.marker,
        }),
      },
    }
  },
  addNodeView() {
    return ReactNodeViewRenderer(CustomListItemComponent)
  },

  addKeyboardShortcuts() {
    const isInsideListItem = () => {
      // 自分のListItem内にあるか確認
      const { state } = this.editor
      const { $from } = state.selection

      const listItem = $from.node(-1)

      return listItem?.type.name === this.name
    }
    return {
      Enter: () => {
        if (!isInsideListItem()) return false;
        return enterBehaviors(this.editor);
      },
      "Alt-Enter": () => {
        if (!isInsideListItem()) return false;
        return simpleSplit(this.editor);
      },
      "Shift-Enter": () => {
        const { $from } = this.editor.state.selection

        // 現在の階層にListItemがあるか確認
        let insideListItem = false

        for (let depth = $from.depth; depth > 0; depth--) {
          if ($from.node(depth).type.name === this.name) {
            insideListItem = true
            break
          }
        }

        if (!insideListItem) {
          return false
        }
        this.editor.commands.setHardBreak();
        return true;
      },
      // なぜか基本動作なのに動かないTab系２つ
      Tab: () => {
        if (!isInsideListItem()) return false;
        return this.editor.commands.sinkListItem(this.name);
      },
      'Shift-Tab': () => {
        if (!isInsideListItem()) return false;
        return this.editor.commands.liftListItem(this.name);
      },
    }
  },
})