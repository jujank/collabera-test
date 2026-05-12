package Java;

import java.util.ArrayList;
import java.util.List;

public class EMS {
    public static void main(String[] args){
        System.out.println("Employee Management System");
        //Employee[] empArr = new Employee[5]; //0 to 4        Employee new Employee();
        ArrayList<Employee> empList = new ArrayList<>(); //dynamic array, POLYMORPHISM
        //List<Employee> empList2 = new ArrayList<>(); //dynamic array, POLYMORPHISM
        //Employee e1 = new Employee();

        populate(empList);

        displayAllEmployees(empList);
    }
    
    private static void populate(List<Employee> empList){
        Employee e1 = new Employee(1, "John", 50000, new Department(1, "HR"));

        Employee e2 = new Employee(2, "Jane", 60000, new Department(2, "IT"));

        Employee e3 = new Employee(3, "Bob", 55000, new Department(3, "Finance"));

        empList.add(e1);
        empList.add(e2);
        empList.add(e3);
    }

    private static void displayAllEmployees(List<Employee> empListtt){
        for(Employee emp : empListtt){
            System.out.println("ID: " + emp.getId());
            System.out.println("Name: " + emp.getName());
            System.out.println("Salary: " + emp.getSalary());
            System.out.println("Department Name: " + emp.getDepartment().getDeptName());
            System.out.println();
        }
    }

    private static void deleteEmployee(List<Employee> empList, Employee emp){
        if (empList.contains(emp)){
            empList.remove(emp);
        }
    }
}

class Employee extends Object{ //extends Object is implicit, but we can write it for clarity
    private int id;
    private String name;
    private double salary;
    private Department dept;

    public Employee(int id, String name, double salary, Department dept) {
        this.id = id;
        this.name = name;
        this.salary = salary;
        this.dept = dept;
    }

    public int getId() {
        return id;
    }

    public void setId(int id) {
        this.id = id;
    }

    public String getName() {
        return name;
    }

    public void setName(String name) {
        this.name = name;
    }

    public double getSalary(){
        return salary;
    }

    public void setSalary(double salary) {
        this.salary = salary;
    }

    public Department getDepartment(){
        return dept;
    }

    public void setDepartment(Department dept) {
        this.dept = dept;
    }

    public String toString(){
        return "Department: " + dept.getDeptName();
    }
}

class Department{
    private int id; //this leaves in HEAP
    private String deptName;

    public Department(int id, String deptName) { //1, "HR"
        this.id = id;
        this.deptName = deptName;
    }

    public int getId(){
        return id;
    }

    public void setId(int id) {
        this.id = id;
    }

    public String getDeptName() {
        return deptName;
    }

    public void setDeptName(String deptName) {
        this.deptName = deptName;
    }

}
