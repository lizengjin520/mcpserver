"""Tests for Java class summarization."""

from server import summarize_java_class


def test_simple_class():
    """Test summarization of a simple class."""
    java_code = '''
public class Calculator {
    private int internalValue;

    public int add(int a, int b) {
        return a + b;
    }

    public int subtract(int a, int b) {
        return a - b;
    }

    private void log(String msg) {
        System.out.println(msg);
    }
}
'''
    result = summarize_java_class(java_code)
    print("=== Simple Class Result ===")
    print(result)
    print()


def test_class_with_fields_and_constructor():
    """Test class with public fields and constructor."""
    java_code = '''
public class User {
    private String password;
    public String name;
    public static final int MAX_AGE = 150;

    public User(String name) {
        this.name = name;
    }

    public String getName() {
        return name;
    }
}
'''
    result = summarize_java_class(java_code)
    print("=== Class with Fields and Constructor Result ===")
    print(result)
    print()


def test_interface():
    """Test interface summarization."""
    java_code = '''
public interface UserService {
    User findById(Long id);
    List<User> findAll();
    default void log(String msg) {
        System.out.println(msg);
    }
}
'''
    result = summarize_java_class(java_code)
    print("=== Interface Result ===")
    print(result)
    print()


def test_multiline_signature():
    """Test multi-line method signatures."""
    java_code = '''
public class UserRepository {

    public User findById(Long id)
            throws UserNotFoundException,
                   DatabaseException {
        return database.query(id);
    }

    public List<User> findAll(
            String name,
            int page,
            int pageSize) {
        return database.findAll(name, page, pageSize);
    }

    public void save(
            @Valid User user)
            throws ValidationException {
        database.save(user);
    }
}
'''
    result = summarize_java_class(java_code)
    print("=== Multi-line Signature Result ===")
    print(result)
    print()


def test_full_example():
    """Test full example with annotations and multi-line."""
    java_code = '''
package com.example;

import java.util.List;

@Service
public class UserService {
    private static final Logger log = LoggerFactory.getLogger(UserService.class);
    private UserRepository repository;
    public static final String DEFAULT_ROLE = "user";

    public UserService(UserRepository repository) {
        this.repository = repository;
    }

    @Transactional
    @Cacheable("users")
    public User findById(Long id)
            throws UserNotFoundException {
        return repository.findById(id);
    }

    public List<User> findAll() {
        return repository.findAll();
    }

    private void validateUser(User user) {
        if (user.getName() == null) {
            throw new IllegalArgumentException("Name required");
        }
    }
}
'''
    result = summarize_java_class(java_code)
    print("=== Full Example Result ===")
    print(result)


def test_code_search():
    """Test code search functionality."""
    import tempfile
    import os
    from server import code_search

    # 创建临时测试目录和文件
    with tempfile.TemporaryDirectory() as tmpdir:
        # 创建测试文件
        java_file = os.path.join(tmpdir, "TestService.java")
        with open(java_file, 'w', encoding='utf-8') as f:
            f.write('''
package com.example;

import java.util.List;

@Service
public class TestService {
    private static final Logger log = LoggerFactory.getLogger(TestService.class);

    public User findById(Long id) {
        return repository.findById(id);
    }

    public List<User> findAll() {
        // 查询所有用户
        return repository.findAll();
    }

    /* 多行注释
       这里是被搜索的内容
    */
    public void save(User user) {
        repository.save(user);
    }
}
''')

        py_file = os.path.join(tmpdir, "helper.py")
        with open(py_file, 'w', encoding='utf-8') as f:
            f.write('''
def find_user(user_id):
    """根据ID查找用户"""
    return db.query(user_id)

def save_user(user):
    # 保存用户到数据库
    db.insert(user)
''')

        print("=== Test: Search 'findById' in single file ===")
        result = code_search(query="findById", target_path=java_file, context_lines=2)
        print(result)
        print()

        print("=== Test: Search 'save' in directory ===")
        result = code_search(query="save", target_path=tmpdir, context_lines=1)
        print(result)
        print()

        print("=== Test: Search with special char (should error) ===")
        result = code_search(query="test*", target_path=tmpdir)
        print(result)
        print()

        print("=== Test: Search with dot path (should error) ===")
        result = code_search(query="test", target_path=".")
        print(result)
        print()

        print("=== Test: Search non-existent keyword ===")
        result = code_search(query="nonexistentKeyword12345", target_path=tmpdir)
        print(result)



def test_read_pom_dependencies():
    """Test reading pom.xml dependencies."""
    import tempfile
    import os
    from server import read_pom_dependencies

    # 创建临时测试目录和 pom.xml 文件
    with tempfile.TemporaryDirectory() as tmpdir:
        # 创建测试用的 pom.xml
        pom_file = os.path.join(tmpdir, "pom.xml")
        pom_content = '''<?xml version="1.0" encoding="UTF-8"?>
<project xmlns="http://maven.apache.org/POM/4.0.0"
         xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
         xsi:schemaLocation="http://maven.apache.org/POM/4.0.0 http://maven.apache.org/xsd/maven-4.0.0.xsd">
    <modelVersion>4.0.0</modelVersion>

    <groupId>com.example</groupId>
    <artifactId>test-project</artifactId>
    <version>1.0.0</version>

    <dependencies>
        <dependency>
            <groupId>org.springframework</groupId>
            <artifactId>spring-core</artifactId>
            <version>5.3.20</version>
        </dependency>
        <dependency>
            <groupId>org.springframework.boot</groupId>
            <artifactId>spring-boot-starter-web</artifactId>
            <version>2.7.0</version>
        </dependency>
        <dependency>
            <groupId>org.projectlombok</groupId>
            <artifactId>lombok</artifactId>
            <version>1.18.24</version>
            <scope>provided</scope>
        </dependency>
        <!-- 测试依赖 -->
        <dependency>
            <groupId>junit</groupId>
            <artifactId>junit</artifactId>
            <version>4.13.2</version>
            <scope>test</scope>
        </dependency>
    </dependencies>
</project>
'''
        with open(pom_file, 'w', encoding='utf-8') as f:
            f.write(pom_content)

        print("=== Test: Read pom.xml dependencies (direct mode) ===")
        result = read_pom_dependencies(pom_file_path="pom.xml", use_effective=False)
        print(result)
        print()

        print("=== Test: Read pom.xml with invalid path ===")
        result = read_pom_dependencies(pom_file_path="/nonexistent/path/pom.xml")
        print(result)
        print()

        print("=== Test: Read with empty path ===")
        result = read_pom_dependencies(pom_file_path="")
        print(result)
        print()

        print("=== Test: Read with use_effective=True (may fail if mvn not installed) ===")
        result = read_pom_dependencies(pom_file_path=pom_file, use_effective=True)
        print(result)


if __name__ == "__main__":
    test_simple_class()
    test_class_with_fields_and_constructor()
    test_interface()
    test_multiline_signature()
    test_full_example()
    test_code_search()
    test_read_pom_dependencies()