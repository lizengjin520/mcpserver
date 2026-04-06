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


if __name__ == "__main__":
    test_simple_class()
    test_class_with_fields_and_constructor()
    test_interface()
    test_multiline_signature()
    test_full_example()