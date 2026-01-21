"""
Todo CLI Tool - 命令行待办事项管理工具
阶段一项目示例代码
"""
import json
import argparse
from pathlib import Path
from datetime import datetime
from typing import List, Dict, Optional


class TodoManager:
    """待办事项管理器"""
    
    def __init__(self, data_file: str = "todos.json"):
        self.data_file = Path(data_file)
        self.tasks = self._load_tasks()
        self.next_id = self._get_next_id()
    
    def _load_tasks(self) -> List[Dict]:
        """从JSON文件加载任务"""
        if self.data_file.exists():
            try:
                with open(self.data_file, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    return data.get('tasks', [])
            except (json.JSONDecodeError, IOError) as e:
                print(f"Error loading tasks: {e}")
                return []
        return []
    
    def _save_tasks(self):
        """保存任务到JSON文件"""
        try:
            with open(self.data_file, 'w', encoding='utf-8') as f:
                json.dump({'tasks': self.tasks}, f, indent=2, ensure_ascii=False)
        except IOError as e:
            print(f"Error saving tasks: {e}")
    
    def _get_next_id(self) -> int:
        """获取下一个可用的ID"""
        if not self.tasks:
            return 1
        return max(task['id'] for task in self.tasks) + 1
    
    def add_task(self, description: str) -> int:
        """添加新任务"""
        task = {
            'id': self.next_id,
            'description': description,
            'completed': False,
            'created_at': datetime.now().isoformat()
        }
        self.tasks.append(task)
        self.next_id += 1
        self._save_tasks()
        return task['id']
    
    def list_tasks(self, show_completed: bool = True):
        """列出所有任务"""
        if not self.tasks:
            print("No tasks found.")
            return
        
        for task in self.tasks:
            if not show_completed and task['completed']:
                continue
            
            status = '[X]' if task['completed'] else '[ ]'
            created_at = datetime.fromisoformat(task['created_at'])
            formatted_time = created_at.strftime('%Y-%m-%d %H:%M:%S')
            
            print(f"{task['id']}. {status} {task['description']} (Created: {formatted_time})")
    
    def complete_task(self, task_id: int) -> bool:
        """标记任务为完成"""
        task = self._find_task(task_id)
        if task:
            task['completed'] = True
            self._save_tasks()
            return True
        return False
    
    def delete_task(self, task_id: int) -> bool:
        """删除任务"""
        task = self._find_task(task_id)
        if task:
            self.tasks.remove(task)
            self._save_tasks()
            return True
        return False
    
    def clear_tasks(self, completed_only: bool = False):
        """清空任务"""
        if completed_only:
            self.tasks = [task for task in self.tasks if not task['completed']]
        else:
            self.tasks = []
        self._save_tasks()
    
    def _find_task(self, task_id: int) -> Optional[Dict]:
        """根据ID查找任务"""
        for task in self.tasks:
            if task['id'] == task_id:
                return task
        return None


def main():
    """主函数"""
    parser = argparse.ArgumentParser(description='Todo CLI Tool - Manage your tasks')
    subparsers = parser.add_subparsers(dest='command', help='Available commands')
    
    # add 命令
    add_parser = subparsers.add_parser('add', help='Add a new task')
    add_parser.add_argument('description', help='Task description')
    
    # list 命令
    list_parser = subparsers.add_parser('list', help='List all tasks')
    list_parser.add_argument('--active-only', action='store_true', 
                           help='Show only active (incomplete) tasks')
    
    # complete 命令
    complete_parser = subparsers.add_parser('complete', help='Mark a task as completed')
    complete_parser.add_argument('task_id', type=int, help='Task ID to complete')
    
    # delete 命令
    delete_parser = subparsers.add_parser('delete', help='Delete a task')
    delete_parser.add_argument('task_id', type=int, help='Task ID to delete')
    
    # clear 命令
    clear_parser = subparsers.add_parser('clear', help='Clear all tasks')
    clear_parser.add_argument('--completed-only', action='store_true',
                            help='Clear only completed tasks')
    
    args = parser.parse_args()
    
    # 如果没有提供命令，显示帮助
    if not args.command:
        parser.print_help()
        return
    
    # 创建TodoManager实例
    manager = TodoManager()
    
    # 执行相应命令
    try:
        if args.command == 'add':
            task_id = manager.add_task(args.description)
            print(f"Task added: {args.description} (ID: {task_id})")
        
        elif args.command == 'list':
            manager.list_tasks(show_completed=not args.active_only)
        
        elif args.command == 'complete':
            if manager.complete_task(args.task_id):
                print(f"Task {args.task_id} marked as completed.")
            else:
                print(f"Task {args.task_id} not found.")
        
        elif args.command == 'delete':
            if manager.delete_task(args.task_id):
                print(f"Task {args.task_id} deleted.")
            else:
                print(f"Task {args.task_id} not found.")
        
        elif args.command == 'clear':
            manager.clear_tasks(completed_only=args.completed_only)
            if args.completed_only:
                print("All completed tasks cleared.")
            else:
                print("All tasks cleared.")
    
    except KeyboardInterrupt:
        print("\nOperation cancelled.")
    except Exception as e:
        print(f"Error: {e}")


if __name__ == '__main__':
    main()

